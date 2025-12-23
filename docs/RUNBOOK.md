# Runbook

## Deploy (local dev)
1) Enable Kubernetes in Docker Desktop
2) Apply CRD + RBAC:
   - `powershell -ExecutionPolicy Bypass -File scripts/apply-all.ps1`
3) Run operator locally:
   - `.\.venv\Scripts\Activate.ps1`
   - `cd operator`
   - `kopf run --standalone operator.py`
4) Apply the sample CR:
   - `kubectl apply -f k8s/sample-cr.yaml`

## Access the app
- Port-forward:
  - `kubectl -n kubeops port-forward svc/demo-app 8000:80`
- Test:
  - `curl http://localhost:8000/healthz`
  - `curl http://localhost:8000/readyz`

## Debug
- Operator logs: terminal running kopf
- Pod status:
  - `kubectl -n kubeops get pods`
  - `kubectl -n kubeops describe pod <name>`
- App logs:
  - `kubectl -n kubeops logs deploy/demo-app`
- Postgres logs:
  - `kubectl -n kubeops logs deploy/demo-postgres`
