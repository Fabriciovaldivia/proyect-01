# Proyecto básico: Flask + Docker + Kubernetes + Terraform (ECR)

Objetivo: crear un proyecto paso a paso para aprender a construir una aplicación, dockerizarla, desplegarla en Kubernetes y preparar Terraform para crear un repositorio ECR en AWS.

Estructura principal:
- [app.py](c:/AUTOMATIZACION/automatizaciones_skills/automatizaciones/CLOUDCAMP/KUBERNETES/PROYECTO01/app.py) — aplicación Flask simple
- [Dockerfile](c:/AUTOMATIZACION/automatizaciones_skills/automatizaciones/CLOUDCAMP/KUBERNETES/PROYECTO01/Dockerfile) — imagen para la app
- k8s/ — manifiestos Kubernetes: [deployment.yaml](c:/AUTOMATIZACION/automatizaciones_skills/automatizaciones/CLOUDCAMP/KUBERNETES/PROYECTO01/k8s/deployment.yaml), [service.yaml](c:/AUTOMATIZACION/automatizaciones_skills/automatizaciones/CLOUDCAMP/KUBERNETES/PROYECTO01/k8s/service.yaml)
- terraform/ — Terraform para crear un repositorio ECR en AWS: [main.tf](c:/AUTOMATIZACION/automatizaciones_skills/automatizaciones/CLOUDCAMP/KUBERNETES/PROYECTO01/terraform/main.tf)

Comandos rápidos:

1) Ejecutar localmente sin Docker (virtualenv recomendado):

```bash
python -m venv env
env\Scripts\activate
pip install -r requirements.txt
python app.py
```

2) Construir y probar la imagen Docker localmente:

```bash
docker build -t flask-example:latest .
docker run -p 5000:5000 flask-example:latest
```

3) (Opcional) Push a ECR (tras crear el repo con Terraform):

```bash
# Inicializar Terraform
cd terraform
terraform init
terraform apply

# Autenticar Docker en ECR (AWS CLI)
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account>.dkr.ecr.us-east-1.amazonaws.com
docker tag flask-example:latest <account>.dkr.ecr.us-east-1.amazonaws.com/flask-example:latest
docker push <account>.dkr.ecr.us-east-1.amazonaws.com/flask-example:latest
```

4) Actualizar el manifiesto `k8s/deployment.yaml` con la imagen publicada y desplegar:

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl get svc
```

Explicaciones línea a línea

- Los archivos contienen comentarios inline para explicación rápida. Revisa `app.py` y `Dockerfile` para ver porqué se usa cada instrucción.
- `k8s/deployment.yaml` muestra un `Deployment` con `replicas: 2` para alta disponibilidad básica. `service.yaml` expone la app con `LoadBalancer`.
- `terraform/main.tf` crea un repositorio ECR mínimo; asume que `aws` CLI y credenciales están configuradas (mencionaste que ya tienes `aws config`).

Siguientes pasos sugeridos:
- Conectar este repositorio a GitHub y crear un `Docker build` + `push` pipeline con GitHub Actions.
- Aprender a crear un clúster EKS con Terraform (próxima lección: EKS + networking + node groups).

¿Quieres que configure el `workflow` de GitHub Actions para construir y subir la imagen a ECR automáticamente? Puedo añadirlo y explicar cada línea.
