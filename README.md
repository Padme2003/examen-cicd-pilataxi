# 🚀 CI/CD Pipeline Demo - Examen Final

## 📋 Información del Proyecto

**Estudiante:** Pamela Pilataxi  
**Curso:** 5-VE-B-SD4-515-2025-II  
**Institución:** Instituto Superior Tecnológico de Turismo y Patrimonio Yavirac  
**Versión:** 1.0.5  
**Subdominio:** pilataxi.byronrm.com

---

## 🎯 Descripción

Proyecto completo de integración continua y entrega continua (CI/CD) que implementa:

- ✅ Aplicación Flask con chatbot de IA
- ✅ Tests automatizados con pytest
- ✅ Pipeline CI/CD con GitHub Actions
- ✅ Publicación de imagen Docker en GitHub Packages (GHCR)
- ✅ Despliegue automático a VPS usando Docker Swarm
- ✅ Configuración de subdominio con SSL

---

## 🏗️ Arquitectura del Proyecto

```
.
├── app.py                      # Aplicación Flask principal
├── test_app.py                 # Tests automatizados
├── requirements.txt            # Dependencias Python
├── Dockerfile                  # Construcción de imagen Docker
├── pilataxi-stack.yml         # Configuración Docker Swarm
├── .github/
│   └── workflows/
│       └── ci-cd.yml          # Pipeline GitHub Actions
├── .gitignore
└── README.md
```

---

## 🛠️ Tecnologías Utilizadas

- **Backend:** Flask 3.0.0
- **Testing:** pytest, pytest-cov
- **Containerización:** Docker
- **Orquestación:** Docker Swarm
- **CI/CD:** GitHub Actions
- **Registry:** GitHub Container Registry (GHCR)
- **Reverse Proxy:** Traefik (en VPS)
- **SSL:** Let's Encrypt

---

## 🚀 Funcionalidades de la Aplicación

### Endpoints Disponibles

| Endpoint | Método | Descripción |
|----------|--------|-------------|
| `/` | GET | Página principal con interfaz web |
| `/health` | GET | Health check (retorna status y versión) |
| `/api/chat` | POST | API del chatbot con IA |

### Chatbot con IA

El chatbot puede responder a preguntas sobre:
- Saludos generales
- CI/CD y DevOps
- Docker y contenedores
- Respuestas por defecto para otros temas

---

## 📦 Pipeline CI/CD

### Stages del Pipeline

#### 1️⃣ **Test Stage**
- Checkout del código
- Setup de Python 3.11
- Instalación de dependencias
- Ejecución de tests con pytest
- Reporte de cobertura

#### 2️⃣ **Build and Push Stage**
- Login a GitHub Container Registry
- Construcción de imagen Docker
- Tag de imagen: `pilataxi:1.0.5` y `pilataxi:latest`
- Push a GHCR

#### 3️⃣ **Deploy Stage**
- Conexión SSH al VPS
- Pull de la imagen actualizada
- Despliegue del stack en Docker Swarm
- Verificación del despliegue

---

## 🔧 Configuración Inicial

### 1. Crear el Repositorio en GitHub

```bash
# Inicializar repositorio local
git init

# Crear rama pilataxi
git checkout -b pilataxi

# Agregar archivos
git add .
git commit -m "Initial commit: Complete CI/CD project setup"

# Conectar con repositorio remoto
git remote add origin https://github.com/[TU-USUARIO]/[TU-REPO].git
git push -u origin pilataxi
```

### 2. Configurar Secrets en GitHub

Ve a: **Settings → Secrets and variables → Actions → New repository secret**

Agrega los siguientes secrets:

| Secret Name | Descripción | Ejemplo |
|------------|-------------|---------|
| `VPS_HOST` | IP del servidor VPS | `123.45.67.89` |
| `VPS_USERNAME` | Usuario SSH | `root` o `ubuntu` |
| `VPS_SSH_KEY` | Clave privada SSH | Contenido completo de la clave |

> **Nota:** El puerto SSH es **1987** y está configurado directamente en el workflow. `GITHUB_TOKEN` se proporciona automáticamente por GitHub Actions

### 3. Preparar el VPS

#### Instalar Docker y Docker Swarm

```bash
# Instalar Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# Inicializar Swarm
docker swarm init

# Crear red para Traefik
docker network create --driver=overlay traefik-public
```

#### Crear directorio para stacks

```bash
mkdir -p /opt/stacks
```

#### Subir el archivo de stack al VPS

```bash
# Desde tu máquina local
scp pilataxi-stack.yml user@vps-ip:/opt/stacks/pilataxi-stack.yml
```

#### Configurar variable de entorno

```bash
# En el VPS, editar /etc/environment o crear un script
export GITHUB_USERNAME="tu-usuario-github"
```

### 4. Configurar DNS

En tu proveedor de DNS (donde esté registrado byronrm.com):

```
Tipo: A
Host: pilataxi
Valor: [IP-DEL-VPS]
TTL: 300
```

---

## 🧪 Tests

### Ejecutar tests localmente

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar todos los tests
pytest test_app.py -v

# Ejecutar con cobertura
pytest test_app.py -v --cov=app --cov-report=html
```

### Tests incluidos

- ✅ Test de página principal
- ✅ Test de endpoint health
- ✅ Test de API de chat (casos exitosos y de error)
- ✅ Tests de respuestas de IA
- ✅ Tests de manejo de errores

---

## 🐳 Docker

### Construir imagen localmente

```bash
docker build -t pilataxi:1.0.5 .
```

### Ejecutar contenedor localmente

```bash
docker run -d -p 5000:5000 --name pilataxi-app pilataxi:1.0.5
```

### Acceder a la aplicación

```
http://localhost:5000
```

---

## 📊 Monitoreo y Verificación

### Verificar la imagen en GHCR

```
https://github.com/[TU-USUARIO]?tab=packages
```

### Verificar el despliegue en el VPS

```bash
# Ver servicios del stack
docker service ls

# Ver logs del servicio
docker service logs pilataxi-stack_pilataxi-app

# Ver réplicas
docker service ps pilataxi-stack_pilataxi-app
```

### Verificar el subdominio

```
https://pilataxi.byronrm.com
```

---

## 🔄 Flujo de Trabajo

1. **Desarrollador hace push a rama `pilataxi`**
   ```bash
   git add .
   git commit -m "Update feature"
   git push origin pilataxi
   ```

2. **GitHub Actions se activa automáticamente**
   - Ejecuta tests
   - Construye imagen Docker
   - Publica en GHCR
   - Despliega en VPS

3. **La aplicación se actualiza automáticamente en el VPS**
   - Sin intervención manual
   - Con rollback automático en caso de falla
   - Con health checks configurados

---

## 📈 Mejoras Futuras

- [ ] Implementar monitoreo con Prometheus y Grafana
- [ ] Agregar notificaciones de Slack/Discord
- [ ] Implementar blue-green deployment
- [ ] Agregar más tests de integración
- [ ] Configurar staging environment

---

## 🐛 Troubleshooting

### El pipeline falla en tests
```bash
# Verificar tests localmente
pytest test_app.py -v
```

### La imagen no se publica en GHCR
- Verificar que `GITHUB_TOKEN` tenga permisos
- Verificar configuración de packages en GitHub

### El despliegue falla
- Verificar secrets de SSH
- Verificar que el archivo stack esté en `/opt/stacks/`
- Verificar logs: `docker service logs pilataxi-stack_pilataxi-app`

### El subdominio no resuelve
- Verificar configuración DNS
- Esperar propagación DNS (puede tomar hasta 24h)
- Verificar que Traefik esté configurado correctamente

---

## 📝 Rúbrica de Evaluación

| Criterio | Puntos | Estado |
|----------|--------|--------|
| Uso correcto de Git y repositorio | 1 pts | ✅ |
| Imagen publicada en GHCR | 2 pts | ✅ |
| Pipeline CI funcional | 1 pts | ✅ |
| Pipeline CD funcional | 6 pts | ✅ |
| **TOTAL** | **10 pts** | ✅ |

---

## 📄 Licencia

Este proyecto es parte de un examen académico.

---

## 👤 Autor

**Pamela Pilataxi**  
Instituto Superior Tecnológico de Turismo y Patrimonio Yavirac  
Desarrollo de Software - 2024/2025

---

## 🙏 Agradecimientos

- Instituto Yavirac
- Profesor Byron
- Equipo de desarrollo (Javier Villarroel, David Villagómez)
