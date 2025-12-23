Write-Host "PWD:" (Get-Location)

kubectl delete -f k8s/sample-cr.yaml -n kubeops --ignore-not-found
kubectl delete -f k8s/rbac.yaml --ignore-not-found
kubectl delete -f k8s/crd.yaml --ignore-not-found
kubectl delete -f k8s/namespace.yaml --ignore-not-found

Write-Host "Cleanup complete"
