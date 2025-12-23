# Architecture

## Components
- **PlatformApp CR** (Custom Resource): desired state for app + postgres
- **KOPF Operator**: reconciles CR into Kubernetes Deployments/Services
- **FastAPI App**: exposes /healthz /readyz and a Notes API
- **Postgres**: stores notes

## Reconciliation flow
1. User applies PlatformApp CR
2. Operator ensures Postgres Deployment + Service exist
3. Operator ensures App Deployment + Service exist
4. App runs simple schema creation on startup (idempotent)

## Upgrade/Rollback
- Update `spec.app.image` in the CR to roll forward/back
- Operator patches the Deployment (Kubernetes rollout handles the rest)
