import kopf
from kubernetes import client, config
from kubernetes.client.rest import ApiException

from k8s_resources import (
    postgres_deployment, postgres_service,
    app_deployment, app_service,
)

GROUP = "platform.denvr.demo"
VERSION = "v1alpha1"
PLURAL = "platformapps"

def load_kube():
    try:
        config.load_incluster_config()
    except Exception:
        config.load_kube_config()

def apply_object(obj: dict):
    kind = obj["kind"]
    api_version = obj["apiVersion"]
    namespace = obj["metadata"].get("namespace", "default")

    if api_version == "v1":
        core = client.CoreV1Api()
        if kind == "Service":
            name = obj["metadata"]["name"]
            try:
                core.read_namespaced_service(name, namespace)
                core.patch_namespaced_service(name, namespace, obj)
            except ApiException as e:
                if e.status == 404:
                    core.create_namespaced_service(namespace, obj)
                else:
                    raise
            return

    if api_version == "apps/v1" and kind == "Deployment":
        apps = client.AppsV1Api()
        name = obj["metadata"]["name"]
        try:
            apps.read_namespaced_deployment(name, namespace)
            apps.patch_namespaced_deployment(name, namespace, obj)
        except ApiException as e:
            if e.status == 404:
                apps.create_namespaced_deployment(namespace, obj)
            else:
                raise
        return

    raise ValueError(f"Unsupported object: {api_version} {kind}")

@kopf.on.startup()
def startup(**_):
    load_kube()

@kopf.on.create(GROUP, VERSION, PLURAL)
@kopf.on.update(GROUP, VERSION, PLURAL)
def reconcile(spec, name, namespace, status, **_):
    """
    Reconcile desired state:
    - Ensure Postgres Deployment+Service
    - Ensure App Deployment+Service
    - Update status with last applied images
    """
    pg = spec.get("postgres", {})
    app = spec.get("app", {})

    pg_image = pg.get("image", "postgres:16")
    db_user = pg.get("user", "appuser")
    db_pass = pg.get("password", "apppass")
    db_name = pg.get("db", "appdb")

    app_image = app.get("image", "ghcr.io/waltberry/kubeops-app:0.1.0")

    # Apply DB resources
    apply_object(postgres_deployment(name, namespace, pg_image, db_user, db_pass, db_name))
    apply_object(postgres_service(name, namespace))

    # Apply app resources
    apply_object(app_deployment(name, namespace, app_image, db_user, db_pass, db_name))
    apply_object(app_service(name, namespace))

    return {
        "postgresImage": pg_image,
        "appImage": app_image,
        "ready": True
    }
