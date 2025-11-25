# ⚡ COMANDOS RÁPIDOS - REFERENCIA

## 🚀 COMANDOS PARA INICIAR EL PROYECTO

### 1. Configurar Repositorio GitHub

```bash
# Crear directorio
mkdir examen-cicd-pilataxi
cd examen-cicd-pilataxi

# Copiar todos los archivos del proyecto aquí

# Inicializar git
git init
git checkout -b pilataxi

# Primer commit
git add .
git commit -m "Initial commit: Complete CI/CD project setup"

# Conectar con GitHub (cambiar TU-USUARIO por tu usuario real)
git remote add origin https://github.com/TU-USUARIO/examen-cicd-pilataxi.git
git push -u origin pilataxi
```

### 2. Configurar VPS

```bash
# Copiar script al VPS
scp -P 1987 setup-vps.sh usuario@IP-VPS:~/

# Conectar al VPS
ssh -p 1987 usuario@IP-VPS

# Editar y ejecutar script
nano setup-vps.sh  # Cambiar GITHUB_USERNAME
sudo bash setup-vps.sh

# Copiar archivo de stack
exit
scp -P 1987 pilataxi-stack.yml usuario@IP-VPS:/opt/stacks/

# Editar stack con tu usuario real
ssh -p 1987 usuario@IP-VPS
sudo nano /opt/stacks/pilataxi-stack.yml
# Cambiar: image: ghcr.io/TU-USUARIO-REAL/pilataxi:1.0.5
```

### 3. Configurar Secrets en GitHub

```
Ir a: Settings → Secrets and variables → Actions → New repository secret

Agregar:
- VPS_HOST: [IP del VPS]
- VPS_USERNAME: [usuario SSH]
- VPS_SSH_KEY: [contenido de ~/.ssh/id_rsa]

Nota: El puerto 1987 está configurado en el workflow
```

### 4. Configurar DNS

```
Tipo: A
Host: pilataxi
Valor: [IP-VPS]
TTL: 300
```

---

## 🧪 COMANDOS DE TESTING

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar tests
pytest test_app.py -v

# Tests con cobertura
pytest test_app.py -v --cov=app --cov-report=html

# Ver reporte de cobertura
open htmlcov/index.html  # En Mac
# o
xdg-open htmlcov/index.html  # En Linux
```

---

## 🐳 COMANDOS DOCKER LOCALES

```bash
# Construir imagen
docker build -t pilataxi:1.0.5 .

# Ejecutar contenedor
docker run -d -p 5000:5000 --name pilataxi-app pilataxi:1.0.5

# Ver logs
docker logs pilataxi-app

# Detener y eliminar
docker stop pilataxi-app
docker rm pilataxi-app

# Probar aplicación
curl http://localhost:5000
curl http://localhost:5000/health
```

---

## 🔍 COMANDOS DE VERIFICACIÓN EN VPS

```bash
# Conectar al VPS
ssh -p 1987 usuario@IP-VPS

# Ver stacks activos
docker stack ls

# Ver servicios
docker service ls

# Ver servicios del stack pilataxi
docker service ls | grep pilataxi

# Ver logs del servicio
docker service logs pilataxi-stack_pilataxi-app

# Ver logs en tiempo real
docker service logs -f pilataxi-stack_pilataxi-app

# Ver réplicas y su estado
docker service ps pilataxi-stack_pilataxi-app

# Ver detalles del servicio
docker service inspect pilataxi-stack_pilataxi-app --pretty

# Verificar red de Traefik
docker network ls | grep traefik

# Ver logs de Traefik
docker service logs traefik-stack_traefik
```

---

## 🔄 COMANDOS PARA ACTUALIZAR EL DESPLIEGUE

```bash
# Después de hacer cambios en el código
git add .
git commit -m "Update: descripción del cambio"
git push origin pilataxi

# El pipeline se ejecutará automáticamente
# Monitorear en: https://github.com/TU-USUARIO/TU-REPO/actions
```

---

## 🐛 COMANDOS DE TROUBLESHOOTING

### Verificar conectividad SSH
```bash
ssh -v -p 1987 usuario@IP-VPS
```

### Verificar DNS
```bash
nslookup pilataxi.byronrm.com
dig pilataxi.byronrm.com
```

### Verificar servicio web
```bash
curl -I https://pilataxi.byronrm.com
curl https://pilataxi.byronrm.com/health
```

### Reiniciar servicio en VPS
```bash
ssh -p 1987 usuario@IP-VPS
docker service update --force pilataxi-stack_pilataxi-app
```

### Ver estado de Docker Swarm
```bash
ssh -p 1987 usuario@IP-VPS
docker info | grep Swarm
docker node ls
```

### Eliminar y redesplegar stack
```bash
ssh -p 1987 usuario@IP-VPS
docker stack rm pilataxi-stack
# Esperar unos segundos
docker stack deploy -c /opt/stacks/pilataxi-stack.yml pilataxi-stack --with-registry-auth
```

### Ver todas las imágenes en el VPS
```bash
ssh -p 1987 usuario@IP-VPS
docker images | grep pilataxi
```

### Limpiar imágenes antiguas
```bash
ssh -p 1987 usuario@IP-VPS
docker image prune -a
```

---

## 📊 COMANDOS DE MONITOREO

### Ver uso de recursos
```bash
ssh -p 1987 usuario@IP-VPS
docker stats
```

### Ver eventos de Docker
```bash
ssh -p 1987 usuario@IP-VPS
docker events
```

### Ver todos los contenedores
```bash
ssh -p 1987 usuario@IP-VPS
docker ps -a
```

---

## 🔐 COMANDOS PARA GITHUB PACKAGES

### Login manual en GHCR
```bash
echo "TU-GITHUB-TOKEN" | docker login ghcr.io -u TU-USUARIO --password-stdin
```

### Pull de imagen desde GHCR
```bash
docker pull ghcr.io/TU-USUARIO/pilataxi:1.0.5
```

### Ver tags de la imagen
```bash
# En GitHub web:
# https://github.com/TU-USUARIO?tab=packages
```

---

## 🔧 COMANDOS ÚTILES DE GIT

### Ver status
```bash
git status
git log --oneline -5
```

### Ver ramas
```bash
git branch -a
```

### Ver diferencias
```bash
git diff
```

### Deshacer último commit (mantener cambios)
```bash
git reset --soft HEAD~1
```

### Ver remotes
```bash
git remote -v
```

---

## 📝 COMANDOS PARA OBTENER INFORMACIÓN

### Obtener tu clave SSH pública
```bash
cat ~/.ssh/id_rsa.pub
```

### Obtener tu clave SSH privada (para GitHub Secrets)
```bash
cat ~/.ssh/id_rsa
```

### Ver IP del VPS
```bash
curl ifconfig.me
```

### Verificar Puerto abierto
```bash
nc -zv IP-VPS 1987
nc -zv IP-VPS 80
nc -zv IP-VPS 443
```

---

## ✅ CHECKLIST DE VERIFICACIÓN RÁPIDA

```bash
# 1. Verificar repositorio
git remote -v
git branch

# 2. Verificar secrets en GitHub (web)
# Settings → Secrets and variables → Actions
# Debe haber 3 secrets: VPS_HOST, VPS_USERNAME, VPS_SSH_KEY

# 3. Verificar VPS
ssh -p 1987 usuario@IP-VPS "docker service ls"

# 4. Verificar DNS
nslookup pilataxi.byronrm.com

# 5. Verificar web
curl -I https://pilataxi.byronrm.com

# 6. Verificar imagen en GHCR
# https://github.com/TU-USUARIO?tab=packages
```

---

## 🚨 COMANDOS DE EMERGENCIA

### Si el despliegue falla completamente
```bash
ssh -p 1987 usuario@IP-VPS

# Eliminar stack
docker stack rm pilataxi-stack

# Limpiar todo
docker system prune -a --volumes

# Reconfigurar
bash setup-vps.sh

# Redesplegar
docker stack deploy -c /opt/stacks/pilataxi-stack.yml pilataxi-stack --with-registry-auth
```

### Si GitHub Actions está bloqueado
```bash
# En GitHub web:
# Settings → Actions → General → Workflow permissions
# Seleccionar: "Read and write permissions"
# Guardar cambios
```

---

## 📞 AYUDA RÁPIDA

### URLs importantes
- Repositorio: `https://github.com/TU-USUARIO/examen-cicd-pilataxi`
- Actions: `https://github.com/TU-USUARIO/examen-cicd-pilataxi/actions`
- Packages: `https://github.com/TU-USUARIO?tab=packages`
- App web: `https://pilataxi.byronrm.com`

### Archivos importantes en VPS
- Stack file: `/opt/stacks/pilataxi-stack.yml`
- Traefik stack: `/opt/stacks/traefik-stack.yml`
- Certificados SSL: `/opt/traefik/acme/acme.json`

---

Este archivo contiene todos los comandos que necesitarás durante el examen.
¡Guárdalo como referencia rápida! 🚀
