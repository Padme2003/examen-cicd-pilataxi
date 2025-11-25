# 📌 NOTAS IMPORTANTES - PAMELA PILATAXI

## ⚠️ PUNTOS CRÍTICOS A RECORDAR

### 1. NOMBRE DE LA RAMA ✅
- **DEBE ser exactamente:** `pilataxi` (tu segundo apellido)
- **NO debe haber** ninguna otra rama en el repositorio
- Verificar con: `git branch -a`

### 2. NOMBRE DE LA IMAGEN ✅
- **Debe ser:** `pilataxi:1.0.5`
- **Publicada en:** GitHub Container Registry (GHCR)
- **Path completo:** `ghcr.io/TU-USUARIO/pilataxi:1.0.5`

### 3. SUBDOMINIO ✅
- **Debe ser:** `pilataxi.byronrm.com`
- Configurar registro A en DNS apuntando a la IP del VPS
- Esperar propagación (5 min - 24 hrs)

### 4. ARQUITECTURA DEL STACK ✅
- **Debe usar:** Docker Swarm (NO Docker Compose simple)
- **Comando correcto:** `docker stack deploy` (NO `docker-compose up`)
- **Archivo debe estar en:** `/opt/stacks/pilataxi-stack.yml`

---

## 🎯 CRITERIOS DE EVALUACIÓN

Según la rúbrica proporcionada:

### Criterio 1: Git y Repositorio (1 punto)
- [x] Estructura clara del proyecto
- [x] Commits organizados con mensajes descriptivos
- [x] Solo existe la rama "pilataxi"
- [x] Todos los archivos necesarios presentes

**Lo que debes mostrar:**
- Screenshot del repositorio en GitHub
- Screenshot mostrando la rama "pilataxi"
- Screenshot del historial de commits

### Criterio 2: Imagen en GHCR (2 puntos)
- [x] Pipeline construye la imagen
- [x] Imagen etiquetada como `pilataxi:1.0.5`
- [x] Imagen visible en GitHub Packages

**Lo que debes mostrar:**
- Screenshot de GitHub Packages mostrando el package "pilataxi"
- Screenshot del tag "1.0.5"
- Screenshot del workflow exitoso en GitHub Actions

### Criterio 3: Pipeline CI (1 punto)
- [x] Tests se ejecutan automáticamente
- [x] Tests fallan si debe fallar (código roto)
- [x] Build completa sin errores

**Lo que debes mostrar:**
- Screenshot del job "test" exitoso
- Screenshot del job "build-and-push" exitoso
- Logs mostrando que todos los tests pasaron

### Criterio 4: Pipeline CD (6 puntos) ⚠️ CRÍTICO
- [x] Se conecta al VPS sin intervención manual
- [x] Actualiza la imagen automáticamente
- [x] Aplicación queda ejecutándose correctamente
- [x] **NOTA:** Se califica el despliegue automático con 0 o 6

**IMPORTANTE:** Este es el criterio más importante (60% de la nota)

**Lo que debes mostrar:**
- Screenshot del job "deploy" exitoso
- Screenshot desde el VPS mostrando: `docker service ls`
- Screenshot desde el VPS mostrando las 2 réplicas corriendo
- Screenshot del navegador mostrando la aplicación en `https://pilataxi.byronrm.com`

---

## 🔍 CHECKLIST ANTES DE ENTREGAR

### GitHub
- [ ] Repositorio creado y público/accesible
- [ ] Solo existe la rama "pilataxi"
- [ ] Todos los archivos están commiteados
- [ ] Los 3 secrets están configurados correctamente:
  - [ ] VPS_HOST
  - [ ] VPS_USERNAME
  - [ ] VPS_SSH_KEY
  - [ ] (Puerto 1987 está en el workflow, no es secret)
- [ ] Pipeline ejecutado y exitoso (los 3 jobs en verde)
- [ ] Package "pilataxi:1.0.5" visible en GitHub Packages

### VPS
- [ ] Docker instalado y Swarm activo
- [ ] Red traefik-public creada
- [ ] Traefik ejecutándose
- [ ] Archivo `/opt/stacks/pilataxi-stack.yml` presente
- [ ] Variable GITHUB_USERNAME configurada
- [ ] Stack pilataxi-stack desplegado
- [ ] 2 réplicas corriendo
- [ ] Servicio respondiendo en el puerto 5000

### DNS y Web
- [ ] DNS configurado: pilataxi.byronrm.com → IP-VPS
- [ ] DNS resolviendo correctamente (verificar con nslookup)
- [ ] HTTPS funcionando (certificado SSL válido)
- [ ] Aplicación accesible desde navegador
- [ ] Chatbot funcionando correctamente
- [ ] Versión 1.0.5 visible en el footer

---

## 🚨 ERRORES COMUNES A EVITAR

### Error 1: Usar "main" en lugar de "pilataxi"
❌ **Incorrecto:**
```yaml
on:
  push:
    branches:
      - main
```

✅ **Correcto:**
```yaml
on:
  push:
    branches:
      - pilataxi
```

### Error 2: Olvidar el flag --with-registry-auth
❌ **Incorrecto:**
```bash
docker stack deploy -c /opt/stacks/pilataxi-stack.yml pilataxi-stack
```

✅ **Correcto:**
```bash
docker stack deploy -c /opt/stacks/pilataxi-stack.yml pilataxi-stack --with-registry-auth
```

### Error 3: Usar Docker Compose en lugar de Docker Stack
❌ **Incorrecto:**
```bash
docker-compose up -d
```

✅ **Correcto:**
```bash
docker stack deploy -c archivo.yml nombre-stack
```

### Error 4: No configurar los permisos de GitHub Actions
- Ir a Settings → Actions → General
- En "Workflow permissions": **Read and write permissions**
- Guardar cambios

### Error 5: Clave SSH incorrecta
- Debe ser la clave **PRIVADA** (no la pública)
- Debe incluir TODO desde `-----BEGIN` hasta `-----END`
- No debe tener espacios extra al inicio/final

---

## 💡 TIPS PARA EL ÉXITO

### Tip 1: Testear Localmente Primero
Antes de hacer push:
```bash
# Ejecutar tests
pytest test_app.py -v

# Construir imagen
docker build -t pilataxi:1.0.5 .

# Probar localmente
docker run -d -p 5000:5000 pilataxi:1.0.5
curl http://localhost:5000
```

### Tip 2: Verificar SSH Antes del Deploy
```bash
# Probar conexión SSH manualmente
ssh -i ~/.ssh/id_rsa usuario@IP-VPS

# Si funciona, copiar el contenido de la clave a GitHub Secrets
cat ~/.ssh/id_rsa
```

### Tip 3: Monitorear el Pipeline en Tiempo Real
- Mientras el pipeline corre, mantén abierta la pestaña de Actions
- Revisa cada job para detectar errores temprano
- Si algo falla, lee los logs completos

### Tip 4: Tener Múltiples Ventanas Abiertas
1. GitHub Actions (para ver el pipeline)
2. Terminal SSH al VPS (para monitorear)
3. Navegador en pilataxi.byronrm.com (para verificar)

### Tip 5: Documentar Todo
Toma screenshots de:
- Cada paso exitoso del pipeline
- El package en GHCR
- Los servicios corriendo en el VPS
- La aplicación web funcionando

---

## 🎓 EVIDENCIAS A CAPTURAR

### Capturas Obligatorias

1. **GitHub - Repositorio**
   - URL del repositorio
   - Vista de la rama "pilataxi"
   - Lista de archivos en el repositorio

2. **GitHub - Actions**
   - Pipeline completo exitoso (los 3 jobs en verde)
   - Detalle del job "test" mostrando tests pasando
   - Detalle del job "build-and-push" mostrando imagen publicada
   - Detalle del job "deploy" mostrando despliegue exitoso

3. **GitHub - Packages**
   - Package "pilataxi" listado
   - Tag "1.0.5" visible
   - Detalles del package

4. **VPS - Terminal**
   ```bash
   docker service ls
   docker service ps pilataxi-stack_pilataxi-app
   docker service logs pilataxi-stack_pilataxi-app --tail 50
   ```

5. **Web - Navegador**
   - Página principal de https://pilataxi.byronrm.com
   - Interacción con el chatbot (enviar mensaje y recibir respuesta)
   - Certificado SSL (candado verde)
   - Versión 1.0.5 en el footer

---

## 📊 ESTRUCTURA FINAL ESPERADA

```
examen-cicd-pilataxi/
├── .github/
│   └── workflows/
│       └── ci-cd.yml          ✅ Pipeline completo
├── .dockerignore              ✅ Optimización
├── .gitignore                 ✅ Archivos a ignorar
├── app.py                     ✅ Aplicación Flask con IA
├── test_app.py                ✅ Tests automatizados
├── requirements.txt           ✅ Dependencias
├── Dockerfile                 ✅ Imagen Docker
├── pilataxi-stack.yml        ✅ Stack para Swarm
├── setup-vps.sh              ✅ Script de configuración
├── README.md                  ✅ Documentación
├── GUIA_PASO_A_PASO.md       ✅ Tutorial
├── COMANDOS_RAPIDOS.md       ✅ Referencia rápida
└── NOTAS_IMPORTANTES.md      ✅ Este archivo
```

---

## 🔄 FLUJO COMPLETO DEL PROYECTO

```
1. DESARROLLADOR
   ↓
   git push origin pilataxi
   ↓
2. GITHUB ACTIONS (CI)
   ↓
   - Ejecuta tests ✅
   - Construye imagen Docker ✅
   - Publica en GHCR ✅
   ↓
3. GITHUB ACTIONS (CD)
   ↓
   - Conecta al VPS vía SSH ✅
   - Pull de nueva imagen ✅
   - Actualiza Docker Stack ✅
   ↓
4. VPS (DOCKER SWARM)
   ↓
   - Despliega 2 réplicas ✅
   - Traefik maneja SSL ✅
   - Aplicación disponible ✅
   ↓
5. USUARIO FINAL
   ↓
   https://pilataxi.byronrm.com ✅
```

---

## ⏰ TIEMPO ESTIMADO DE IMPLEMENTACIÓN

- Configuración inicial del proyecto: 15 min
- Configuración de GitHub: 10 min
- Configuración del VPS: 20 min
- Configuración de DNS: 5 min (+ tiempo de propagación)
- Primer despliegue y pruebas: 15 min
- Verificación y ajustes: 15 min
- Documentación y evidencias: 10 min

**TOTAL: ~1.5 horas** (sin contar propagación de DNS)

---

## 📞 RECURSOS DE AYUDA

### Documentación Oficial
- Docker: https://docs.docker.com/
- GitHub Actions: https://docs.github.com/actions
- Flask: https://flask.palletsprojects.com/

### Comandos de Diagnóstico
```bash
# Ver todo el estado del sistema
ssh usuario@IP-VPS << 'EOF'
  echo "=== Docker Info ==="
  docker info | grep -A 10 Swarm
  
  echo -e "\n=== Networks ==="
  docker network ls
  
  echo -e "\n=== Stacks ==="
  docker stack ls
  
  echo -e "\n=== Services ==="
  docker service ls
  
  echo -e "\n=== Pilataxi Service ==="
  docker service ps pilataxi-stack_pilataxi-app
EOF
```

---

## 🎯 OBJETIVO FINAL

**Demostrar un pipeline CI/CD completamente funcional que:**
1. ✅ Ejecuta tests automáticamente
2. ✅ Construye y publica imágenes Docker
3. ✅ Despliega automáticamente en VPS
4. ✅ Es accesible vía HTTPS en un subdominio

**Sin ninguna intervención manual después del push inicial.**

---

## ✨ MENSAJE FINAL

Pamela, has trabajado duro en tus proyectos de DevOps durante todo el curso. Este examen es la culminación de todo lo que has aprendido:

- ✅ Git y control de versiones
- ✅ Docker y contenedores
- ✅ CI/CD y automatización
- ✅ Infraestructura como código
- ✅ Orquestación con Swarm

Sigue los pasos con calma, verifica cada checkpoint, y tendrás un proyecto exitoso.

**¡Mucho éxito en tu examen!** 🚀

---

**Fecha de creación:** 25 de noviembre de 2025  
**Versión del proyecto:** 1.0.5  
**Estudiante:** Pamela Pilataxi  
**Institución:** Instituto Yavirac
