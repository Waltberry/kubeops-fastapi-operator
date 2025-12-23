# Incident Drills

## Drill 1: App not Ready
- Symptom: readinessProbe fails (/readyz false)
- Checks:
  - `kubectl -n kubeops get pods`
  - `kubectl -n kubeops logs deploy/demo-app`
  - `kubectl -n kubeops logs deploy/demo-postgres`
- Likely causes:
  - Postgres not running / wrong creds
- Fix:
  - Verify CR spec postgres credentials
  - Re-apply CR, check rollout

## Drill 2: Bad image rollout
- Symptom: CrashLoopBackOff after updating spec.app.image
- Actions:
  - Roll back by setting previous known-good image in CR
  - Confirm rollout:
    - `kubectl -n kubeops rollout status deploy/demo-app`
