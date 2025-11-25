# ✅ CHECKLIST FINAL DEL EXAMEN - IMPRIMIBLE

**Estudiante:** Pamela Pilataxi  
**Fecha:** _____________  
**Hora inicio:** _____________  
**Hora fin:** _____________

---

## 📋 FASE 1: PREPARACIÓN (15 min)

### Repositorio GitHub
- [ ] Repositorio creado en GitHub
- [ ] Nombre del repositorio: ______________________________
- [ ] URL del repositorio: ______________________________

### Archivos del Proyecto
- [ ] `app.py` copiado
- [ ] `test_app.py` copiado
- [ ] `requirements.txt` copiado
- [ ] `Dockerfile` copiado
- [ ] `.dockerignore` copiado
- [ ] `.gitignore` copiado
- [ ] `pilataxi-stack.yml` copiado
- [ ] `.github/workflows/ci-cd.yml` copiado (verificar carpetas)
- [ ] `README.md` copiado
- [ ] `setup-vps.sh` copiado

### Git Local
- [ ] `git init` ejecutado
- [ ] Rama "pilataxi" creada: `git checkout -b pilataxi`
- [ ] Archivos agregados: `git add .`
- [ ] Commit inicial: `git commit -m "Initial commit"`
- [ ] Remote agregado: `git remote add origin [URL]`
- [ ] Push realizado: `git push -u origin pilataxi`
- [ ] Verificado en GitHub que la rama existe

---

## 🔐 FASE 2: CONFIGURACIÓN DE SECRETS (10 min)

### Información del VPS
- [ ] IP del VPS: ______________________________
- [ ] Usuario SSH: ______________________________
- [ ] Puerto SSH: **1987** ✅
- [ ] Clave SSH obtenida: `cat ~/.ssh/id_rsa`

### Secrets en GitHub
Ir a: **Settings → Secrets and variables → Actions**

- [ ] `VPS_HOST` creado
- [ ] `VPS_USERNAME` creado
- [ ] `VPS_SSH_KEY` creado (clave completa, incluye BEGIN y END)
- [ ] Total de secrets: 3 ✅
- [ ] Puerto 1987 configurado en el workflow (no es secret)

### Permisos de GitHub Actions
- [ ] Ir a: **Settings → Actions → General**
- [ ] "Workflow permissions": **Read and write permissions** seleccionado
- [ ] Cambios guardados

---

## 🖥️ FASE 3: CONFIGURACIÓN DEL VPS (20 min)

### Conexión Inicial
- [ ] Conexión SSH exitosa: `ssh -p 1987 usuario@IP-VPS`
- [ ] Servidor respondiendo

### Copiar Script
- [ ] Script copiado: `scp -P 1987 setup-vps.sh usuario@IP-VPS:~/`
- [ ] Archivo verificado en VPS

### Editar Script
- [ ] Script abierto: `nano setup-vps.sh`
- [ ] `GITHUB_USERNAME` cambiado a: ______________________________
- [ ] Archivo guardado (Ctrl+X, Y, Enter)

### Ejecutar Script
- [ ] Permisos dados: `chmod +x setup-vps.sh`
- [ ] Script ejecutado: `sudo bash setup-vps.sh`
- [ ] Script completado sin errores
- [ ] Docker instalado ✅
- [ ] Docker Swarm activo ✅
- [ ] Red traefik-public creada ✅
- [ ] Traefik desplegado ✅

### Copiar Stack File
- [ ] Stack copiado: `scp -P 1987 pilataxi-stack.yml usuario@IP-VPS:/opt/stacks/`
- [ ] Archivo verificado: `ssh -p 1987 usuario@IP-VPS "ls -la /opt/stacks/"`

### Editar Stack File
- [ ] Stack abierto: `sudo nano /opt/stacks/pilataxi-stack.yml`
- [ ] Usuario de GitHub actualizado en la línea del `image:`
- [ ] Cambio: `ghcr.io/TU-USUARIO/pilataxi:1.0.5`
- [ ] Archivo guardado

---

## 🌐 FASE 4: CONFIGURACIÓN DNS (5 min)

### Acceso al Panel DNS
- [ ] Panel DNS accedido
- [ ] Dominio: `byronrm.com` localizado

### Crear Registro A
- [ ] Tipo: **A**
- [ ] Host: **pilataxi**
- [ ] Valor: ______________________________ (IP del VPS)
- [ ] TTL: **300**
- [ ] Registro guardado

### Verificación Inicial
- [ ] Comando ejecutado: `nslookup pilataxi.byronrm.com`
- [ ] Resultado: ______________________________

---

## 🚀 FASE 5: PRIMER DESPLIEGUE (15 min)

### Trigger del Pipeline
- [ ] Cambio realizado en código (opcional)
- [ ] Commit: `git add .` y `git commit -m "Test deployment"`
- [ ] Push: `git push origin pilataxi`

### Monitoreo del Pipeline
URL: `https://github.com/TU-USUARIO/TU-REPO/actions`

#### Job 1: Test
- [ ] Job iniciado
- [ ] Tests ejecutándose
- [ ] Job completado ✅
- [ ] Tiempo: __________ segundos

#### Job 2: Build and Push
- [ ] Job iniciado
- [ ] Imagen construyéndose
- [ ] Login a GHCR exitoso
- [ ] Imagen publicada
- [ ] Job completado ✅
- [ ] Tiempo: __________ segundos

#### Job 3: Deploy
- [ ] Job iniciado
- [ ] Conexión SSH exitosa
- [ ] Pull de imagen completado
- [ ] Stack actualizado
- [ ] Job completado ✅
- [ ] Tiempo: __________ segundos

### Estado Final del Pipeline
- [ ] Pipeline completo: ✅ (todos los jobs en verde)
- [ ] Duración total: __________ minutos

---

## 🔍 FASE 6: VERIFICACIÓN (15 min)

### Verificación en GitHub

#### Repositorio
- [ ] URL: ______________________________
- [ ] Solo rama "pilataxi" existe
- [ ] Todos los archivos presentes
- [ ] Screenshot tomado ✅

#### Actions
- [ ] Pipeline ejecutado exitosamente
- [ ] Los 3 jobs en verde
- [ ] Screenshot tomado ✅

#### Packages
- [ ] Package "pilataxi" visible
- [ ] Tag "1.0.5" presente
- [ ] URL del package: ______________________________
- [ ] Screenshot tomado ✅

### Verificación en VPS

```bash
ssh -p 1987 usuario@IP-VPS
```

#### Comandos de Verificación
- [ ] `docker stack ls` ejecutado
  - Resultado: pilataxi-stack debe aparecer
- [ ] `docker service ls` ejecutado
  - Resultado: pilataxi-stack_pilataxi-app debe aparecer
- [ ] `docker service ps pilataxi-stack_pilataxi-app` ejecutado
  - Resultado: 2 réplicas en "Running"
- [ ] Screenshot tomado ✅

#### Logs del Servicio
- [ ] `docker service logs pilataxi-stack_pilataxi-app --tail 50` ejecutado
- [ ] Logs muestran aplicación iniciada
- [ ] Sin errores críticos
- [ ] Screenshot tomado ✅

### Verificación DNS
- [ ] `nslookup pilataxi.byronrm.com` ejecutado
- [ ] DNS resolviendo correctamente
- [ ] IP mostrada: ______________________________

### Verificación Web

#### Acceso HTTPS
- [ ] Navegador abierto
- [ ] URL: `https://pilataxi.byronrm.com`
- [ ] Página carga correctamente
- [ ] Certificado SSL válido (candado verde)
- [ ] Screenshot tomado ✅

#### Funcionalidad
- [ ] Página principal visible
- [ ] Información de estudiante correcta
- [ ] Chatbot visible
- [ ] Mensaje enviado al chatbot: ______________________________
- [ ] Respuesta recibida: ______________________________
- [ ] Versión "1.0.5" visible en footer
- [ ] Screenshot de interacción tomado ✅

---

## 📊 FASE 7: EVIDENCIAS (10 min)

### Screenshots Requeridos
- [ ] 1. Repositorio en GitHub (vista general)
- [ ] 2. Rama "pilataxi" (vista de branches)
- [ ] 3. Pipeline exitoso (Actions, los 3 jobs verdes)
- [ ] 4. Detalle del job "test"
- [ ] 5. Detalle del job "build-and-push"
- [ ] 6. Detalle del job "deploy"
- [ ] 7. GitHub Package (pilataxi:1.0.5)
- [ ] 8. Terminal VPS mostrando `docker service ls`
- [ ] 9. Terminal VPS mostrando las 2 réplicas
- [ ] 10. Navegador mostrando la aplicación web
- [ ] 11. Chatbot funcionando (interacción)
- [ ] 12. Footer con versión 1.0.5

### Organización de Evidencias
- [ ] Carpeta "evidencias" creada
- [ ] Screenshots renombrados descriptivamente
- [ ] Screenshots numerados en orden

---

## 📝 FASE 8: DOCUMENTACIÓN (10 min)

### Información para el Reporte
- [ ] URL del repositorio: ______________________________
- [ ] URL de Actions: ______________________________
- [ ] URL del Package: ______________________________
- [ ] URL del subdominio: https://pilataxi.byronrm.com
- [ ] IP del VPS: ______________________________
- [ ] Fecha de despliegue: ______________________________
- [ ] Hora de despliegue: ______________________________

### Reporte Escrito
- [ ] Descripción del proyecto
- [ ] Tecnologías utilizadas listadas
- [ ] Proceso de implementación descrito
- [ ] Evidencias incluidas
- [ ] Conclusiones escritas

---

## ✅ VERIFICACIÓN FINAL DE RÚBRICA

### Criterio 1: Git y Repositorio (1 punto)
- [ ] ✅ Estructura clara del proyecto
- [ ] ✅ Commits organizados
- [ ] ✅ Mensajes descriptivos
- [ ] ✅ Solo rama "pilataxi" existe
- [ ] ✅ Gestión correcta del repositorio

**Autoevaluación:** _____ / 1 punto

### Criterio 2: Imagen en GHCR (2 puntos)
- [ ] ✅ Pipeline construye la imagen
- [ ] ✅ Imagen etiquetada como "pilataxi:1.0.5"
- [ ] ✅ Imagen publicada en GitHub Packages
- [ ] ✅ Package visible y accesible

**Autoevaluación:** _____ / 2 puntos

### Criterio 3: Pipeline CI Funcional (1 punto)
- [ ] ✅ Tests se ejecutan automáticamente
- [ ] ✅ Tests pasan correctamente
- [ ] ✅ Build completa sin errores
- [ ] ✅ Pipeline falla si código está roto

**Autoevaluación:** _____ / 1 punto

### Criterio 4: Pipeline CD Funcional (6 puntos)
- [ ] ✅ Se conecta al VPS sin intervención manual
- [ ] ✅ Actualiza la imagen automáticamente
- [ ] ✅ Stack se actualiza automáticamente
- [ ] ✅ Aplicación queda ejecutándose correctamente
- [ ] ✅ Subdominio accesible
- [ ] ✅ HTTPS funcionando
- [ ] ✅ Sin configuración manual en el servidor
- [ ] ✅ Despliegue completamente automatizado

**Autoevaluación:** _____ / 6 puntos

---

## 🎯 PUNTUACIÓN TOTAL

**Criterio 1:** _____ / 1  
**Criterio 2:** _____ / 2  
**Criterio 3:** _____ / 1  
**Criterio 4:** _____ / 6  

**TOTAL:** _____ / 10 puntos

---

## 📞 INFORMACIÓN DE CONTACTO (EN CASO DE PROBLEMAS)

**Profesor:** Byron RM  
**Email:** ______________________________  
**Hora del examen:** ______________________________  

---

## ✨ NOTAS ADICIONALES

_______________________________________________________________

_______________________________________________________________

_______________________________________________________________

_______________________________________________________________

_______________________________________________________________

---

## 🎉 PROYECTO COMPLETADO

- [ ] Todos los checkpoints marcados
- [ ] Todas las evidencias capturadas
- [ ] Documentación completa
- [ ] Proyecto funcionando correctamente
- [ ] Listo para entregar

**Firma:** ______________________________  
**Fecha:** ______________________________  
**Hora:** ______________________________

---

**¡Éxito en tu examen, Pamela!** 🚀

---

*Este checklist debe imprimirse y completarse durante el examen.*
