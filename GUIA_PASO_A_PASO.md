# 📚 GUÍA PASO A PASO - IMPLEMENTACIÓN COMPLETA

## ⚡ INICIO RÁPIDO

### Prerequisitos
- ✅ Cuenta de GitHub
- ✅ Acceso a un VPS (servidor Linux)
- ✅ Git instalado localmente
- ✅ Acceso SSH al VPS

---

## 🎯 PARTE 1: CONFIGURACIÓN DEL REPOSITORIO GITHUB

### Paso 1.1: Crear el repositorio en GitHub

1. Ve a https://github.com
2. Click en el botón verde **"New"** o **"New repository"**
3. Nombre del repositorio: `examen-cicd-pilataxi` (o el nombre que prefieras)
4. Selecciona **"Public"** o **"Private"**
5. **NO** marques "Add a README file"
6. Click en **"Create repository"**

### Paso 1.2: Clonar o inicializar localmente

Opción A - Si ya tienes los archivos:
```bash
cd /ruta/donde/tienes/los/archivos
git init
git checkout -b pilataxi
git add .
git commit -m "Initial commit: Complete CI/CD project"
git remote add origin https://github.com/TU-USUARIO/examen-cicd-pilataxi.git
git push -u origin pilataxi
```

Opción B - Si vas a copiar los archivos:
```bash
# Crear directorio del proyecto
mkdir examen-cicd-pilataxi
cd examen-cicd-pilataxi

# Inicializar git
git init
git checkout -b pilataxi

# COPIAR TODOS LOS ARCHIVOS AQUÍ
# (app.py, test_app.py, requirements.txt, Dockerfile, etc.)

git add .
git commit -m "Initial commit: Complete CI/CD project"
git remote add origin https://github.com/TU-USUARIO/examen-cicd-pilataxi.git
git push -u origin pilataxi
```

### Paso 1.3: Verificar que la rama pilataxi existe

En GitHub, ve a tu repositorio y verifica que aparezca la rama **pilataxi**.

---

## 🔐 PARTE 2: CONFIGURACIÓN DEL VPS

### Paso 2.1: Conectarse al VPS

```bash
ssh -p 1987 usuario@IP-DEL-VPS
```

### Paso 2.2: Ejecutar el script de configuración

```bash
# Copiar el script al VPS
scp -P 1987 setup-vps.sh usuario@IP-DEL-VPS:~/

# En el VPS
ssh -p 1987 usuario@IP-DEL-VPS

# Dar permisos de ejecución
chmod +x setup-vps.sh

# IMPORTANTE: Editar el script y cambiar TU-USUARIO-GITHUB
nano setup-vps.sh
# Cambia: GITHUB_USERNAME="TU-USUARIO-GITHUB"
# Por ejemplo: GITHUB_USERNAME="pamelapilataxi"

# Ejecutar como root o con sudo
sudo bash setup-vps.sh
```

### Paso 2.3: Subir el archivo de stack

Desde tu máquina local:

```bash
scp -P 1987 pilataxi-stack.yml usuario@IP-DEL-VPS:/opt/stacks/
```

### Paso 2.4: Editar el stack con tu usuario de GitHub

```bash
ssh -p 1987 usuario@IP-DEL-VPS

# Editar el archivo
sudo nano /opt/stacks/pilataxi-stack.yml

# Cambiar la línea:
# image: ghcr.io/${GITHUB_USERNAME}/pilataxi:1.0.5
# Por:
# image: ghcr.io/TU-USUARIO-REAL/pilataxi:1.0.5

# Por ejemplo:
# image: ghcr.io/pamelapilataxi/pilataxi:1.0.5
```

---

## 🔑 PARTE 3: CONFIGURAR SECRETS EN GITHUB

### Paso 3.1: Ir a Settings del repositorio

1. En tu repositorio de GitHub, click en **"Settings"**
2. En el menú lateral izquierdo, busca **"Secrets and variables"**
3. Click en **"Actions"**
4. Click en **"New repository secret"**

### Paso 3.2: Agregar cada secret

#### Secret 1: VPS_HOST
- **Name:** `VPS_HOST`
- **Secret:** La IP de tu VPS (ejemplo: `123.45.67.89`)
- Click en **"Add secret"**

#### Secret 2: VPS_USERNAME
- **Name:** `VPS_USERNAME`
- **Secret:** El usuario SSH (ejemplo: `root` o `ubuntu`)
- Click en **"Add secret"**

#### Secret 3: VPS_SSH_KEY
- **Name:** `VPS_SSH_KEY`
- **Secret:** El contenido completo de tu clave privada SSH

**Para obtener la clave SSH:**

```bash
# En tu máquina local
cat ~/.ssh/id_rsa

# O si usas otro nombre de clave:
cat ~/.ssh/nombre_de_tu_clave
```

**IMPORTANTE:** Copia TODO el contenido, desde `-----BEGIN` hasta `-----END`

Ejemplo de lo que debes copiar:
```
-----BEGIN OPENSSH PRIVATE KEY-----
b3BlbnNzaC1rZXktdjEAAAAABG5vbmUAAAAEbm9uZQAAAAAAAAABAAABlwAAAAdzc2gtcn
...
(muchas líneas más)
...
-----END OPENSSH PRIVATE KEY-----
```

### Paso 3.3: Verificar los secrets

Deberías ver 3 secrets en total:
- ✅ VPS_HOST
- ✅ VPS_USERNAME
- ✅ VPS_SSH_KEY

**Nota:** El puerto SSH (1987) está configurado directamente en el workflow de GitHub Actions.

---

## 🌐 PARTE 4: CONFIGURAR DNS

### Paso 4.1: Acceder al panel de DNS

Dependiendo de dónde esté registrado el dominio `byronrm.com`, accede al panel de control de DNS.

### Paso 4.2: Crear registro A

Agregar el siguiente registro:

```
Tipo: A
Host: pilataxi
Valor: [IP-DE-TU-VPS]
TTL: 300 (o el valor mínimo permitido)
```

### Paso 4.3: Esperar propagación DNS

La propagación puede tomar de 5 minutos a 24 horas. Para verificar:

```bash
# Desde tu máquina local
nslookup pilataxi.byronrm.com

# O
dig pilataxi.byronrm.com
```

---

## 🚀 PARTE 5: EJECUTAR EL PIPELINE

### Paso 5.1: Hacer un cambio y push

```bash
# En tu proyecto local
cd examen-cicd-pilataxi

# Hacer un pequeño cambio (por ejemplo, editar README.md)
echo "# Test deployment" >> README.md

# Commit y push
git add .
git commit -m "Test: Trigger CI/CD pipeline"
git push origin pilataxi
```

### Paso 5.2: Monitorear el pipeline

1. Ve a tu repositorio en GitHub
2. Click en la pestaña **"Actions"**
3. Verás tu workflow ejecutándose
4. Click en el workflow para ver los detalles

Deberías ver 3 jobs:
- ✅ **test** - Ejecuta los tests
- ✅ **build-and-push** - Construye y publica la imagen
- ✅ **deploy** - Despliega en el VPS

### Paso 5.3: Verificar cada stage

#### Stage 1: Test
- Debe mostrar que todos los tests pasan
- Si falla, revisa los logs y corrige los errores

#### Stage 2: Build and Push
- Debe construir la imagen Docker
- Debe publicarla en GitHub Packages
- Para verificar, ve a tu perfil en GitHub → Packages
- Deberías ver el package `pilataxi` con la versión `1.0.5`

#### Stage 3: Deploy
- Debe conectarse al VPS
- Debe actualizar el stack
- Si falla, revisa los logs

---

## ✅ PARTE 6: VERIFICACIÓN FINAL

### Verificación 1: Imagen en GitHub Packages

1. Ve a tu perfil de GitHub
2. Click en **"Packages"**
3. Deberías ver el package **"pilataxi"**
4. Click en él
5. Verifica que tenga el tag **"1.0.5"**

### Verificación 2: Servicio en el VPS

```bash
ssh usuario@IP-DEL-VPS

# Ver los stacks activos
docker stack ls

# Ver servicios del stack pilataxi
docker service ls | grep pilataxi

# Ver logs
docker service logs pilataxi-stack_pilataxi-app

# Ver réplicas
docker service ps pilataxi-stack_pilataxi-app
```

Deberías ver 2 réplicas ejecutándose.

### Verificación 3: Acceso web

1. Abre tu navegador
2. Ve a: `https://pilataxi.byronrm.com`
3. Deberías ver tu aplicación funcionando

**¿Qué deberías ver?**
- 🎨 Una página con diseño moderno
- 💬 Un chatbot funcional
- ✅ Versión 1.0.5 en el footer
- 🔒 Conexión HTTPS segura (candado verde)

---

## 🐛 SOLUCIÓN DE PROBLEMAS

### Problema 1: El pipeline falla en "test"

**Solución:**
```bash
# Ejecutar tests localmente
cd examen-cicd-pilataxi
pip install -r requirements.txt
pytest test_app.py -v

# Corregir errores y volver a hacer push
```

### Problema 2: El pipeline falla en "build-and-push"

**Posibles causas:**
- Permisos de GitHub Packages no configurados
- Error en el Dockerfile

**Solución:**
1. Ve a Settings → Actions → General
2. En "Workflow permissions", selecciona "Read and write permissions"
3. Guarda los cambios
4. Vuelve a ejecutar el workflow

### Problema 3: El pipeline falla en "deploy"

**Posibles causas:**
- Secrets incorrectos
- VPS no accesible
- Stack file no existe en el VPS

**Solución:**
```bash
# Verificar conexión SSH manualmente
ssh -p 1987 -i ~/.ssh/id_rsa usuario@IP-VPS

# Verificar que el archivo stack existe
ls -la /opt/stacks/pilataxi-stack.yml

# Verificar permisos
sudo chmod 644 /opt/stacks/pilataxi-stack.yml
```

### Problema 4: El subdominio no resuelve

**Solución:**
```bash
# Verificar DNS
nslookup pilataxi.byronrm.com

# Si no resuelve, espera más tiempo o contacta al administrador de DNS
# Mientras tanto, puedes probar con la IP directamente:
curl http://IP-VPS:5000
```

### Problema 5: Error de login en GHCR en el VPS

**Solución:**
```bash
# En el VPS, hacer login manualmente
echo "TU-GITHUB-TOKEN" | docker login ghcr.io -u TU-USUARIO --password-stdin

# Luego volver a ejecutar el deploy
docker stack deploy -c /opt/stacks/pilataxi-stack.yml pilataxi-stack --with-registry-auth
```

---

## 📊 CHECKLIST FINAL

Antes de considerar el proyecto completado, verifica:

- [ ] ✅ Repositorio creado en GitHub
- [ ] ✅ Rama "pilataxi" existe y es la única rama
- [ ] ✅ Todos los archivos están en el repositorio
- [ ] ✅ Pipeline ejecutándose sin errores
- [ ] ✅ Tests pasando (stage 1)
- [ ] ✅ Imagen publicada en GHCR con tag 1.0.5 (stage 2)
- [ ] ✅ Despliegue automático exitoso (stage 3)
- [ ] ✅ Subdominio pilataxi.byronrm.com accesible
- [ ] ✅ Aplicación web funcionando correctamente
- [ ] ✅ Chatbot respondiendo
- [ ] ✅ SSL/HTTPS funcionando
- [ ] ✅ Docker Stack con 2 réplicas ejecutándose

---

## 🎓 EVIDENCIAS PARA EL EXAMEN

Captura de pantalla de:

1. **GitHub:**
   - Repositorio con la rama pilataxi
   - Pipeline exitoso (Actions tab)
   - Package publicado (Packages)

2. **VPS:**
   ```bash
   docker service ls
   docker service ps pilataxi-stack_pilataxi-app
   ```

3. **Web:**
   - Navegador mostrando https://pilataxi.byronrm.com
   - Chatbot funcionando

---

## 🎉 ¡PROYECTO COMPLETADO!

Si todos los checkpoints están marcados, tu proyecto de CI/CD está completamente funcional y cumple con todos los requisitos del examen.

**Puntuación esperada: 10/10** ✅

---

## 📞 CONTACTO

Si tienes dudas adicionales, puedes:
- Revisar la documentación en README.md
- Consultar los logs en GitHub Actions
- Verificar los logs en el VPS

¡Mucho éxito con tu examen! 🚀
