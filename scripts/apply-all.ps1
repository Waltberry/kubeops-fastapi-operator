Write-Host "PWD:" (Get-Location)

kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/crd.yaml
kubectl apply -f k8s/rbac.yaml

Write-Host "Applied namespace + CRD + RBAC"
