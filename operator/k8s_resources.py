def postgres_deployment(name: str, namespace: str, image: str, user: str, password: str, db: str):
    labels = {"app": f"{name}-postgres"}
    return {
        "apiVersion": "apps/v1",
        "kind": "Deployment",
        "metadata": {"name": f"{name}-postgres", "namespace": namespace},
        "spec": {
            "replicas": 1,
            "selector": {"matchLabels": labels},
            "template": {
                "metadata": {"labels": labels},
                "spec": {
                    "containers": [{
                        "name": "postgres",
                        "image": image,
                        "ports": [{"containerPort": 5432}],
                        "env": [
                            {"name": "POSTGRES_USER", "value": user},
                            {"name": "POSTGRES_PASSWORD", "value": password},
                            {"name": "POSTGRES_DB", "value": db},
                        ],
                    }]
                }
            }
        }
    }

def postgres_service(name: str, namespace: str):
    labels = {"app": f"{name}-postgres"}
    return {
        "apiVersion": "v1",
        "kind": "Service",
        "metadata": {"name": f"{name}-postgres", "namespace": namespace},
        "spec": {
            "selector": labels,
            "ports": [{"port": 5432, "targetPort": 5432}],
        }
    }

def app_deployment(name: str, namespace: str, image: str, db_user: str, db_password: str, db_name: str):
    labels = {"app": f"{name}-app"}
    return {
        "apiVersion": "apps/v1",
        "kind": "Deployment",
        "metadata": {"name": f"{name}-app", "namespace": namespace},
        "spec": {
            "replicas": 1,
            "selector": {"matchLabels": labels},
            "template": {
                "metadata": {"labels": labels},
                "spec": {
                    "containers": [{
                        "name": "app",
                        "image": image,
                        "ports": [{"containerPort": 8000}],
                        "env": [
                            {"name": "DB_HOST", "value": f"{name}-postgres"},
                            {"name": "DB_PORT", "value": "5432"},
                            {"name": "DB_USER", "value": db_user},
                            {"name": "DB_PASSWORD", "value": db_password},
                            {"name": "DB_NAME", "value": db_name},
                        ],
                        "readinessProbe": {
                            "httpGet": {"path": "/readyz", "port": 8000},
                            "initialDelaySeconds": 5,
                            "periodSeconds": 5
                        },
                        "livenessProbe": {
                            "httpGet": {"path": "/healthz", "port": 8000},
                            "initialDelaySeconds": 10,
                            "periodSeconds": 10
                        }
                    }]
                }
            }
        }
    }

def app_service(name: str, namespace: str):
    labels = {"app": f"{name}-app"}
    return {
        "apiVersion": "v1",
        "kind": "Service",
        "metadata": {"name": f"{name}-app", "namespace": namespace},
        "spec": {
            "selector": labels,
            "ports": [{"port": 80, "targetPort": 8000}],
        }
    }
