from operator.k8s_resources import app_deployment, postgres_deployment

def test_app_deployment_has_probes():
    obj = app_deployment("demo", "kubeops", "img", "u", "p", "db")
    c = obj["spec"]["template"]["spec"]["containers"][0]
    assert "readinessProbe" in c
    assert "livenessProbe" in c

def test_postgres_deployment_env():
    obj = postgres_deployment("demo", "kubeops", "postgres:16", "u", "p", "db")
    env = obj["spec"]["template"]["spec"]["containers"][0]["env"]
    names = {e["name"] for e in env}
    assert {"POSTGRES_USER","POSTGRES_PASSWORD","POSTGRES_DB"} <= names
