#!/bin/bash

# Script de configuración inicial del VPS
# Ejecutar con: bash setup-vps.sh

set -e

echo "================================================"
echo "🚀 Configuración del VPS para CI/CD"
echo "================================================"

# Colores para output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Variables
GITHUB_USERNAME="TU-USUARIO-GITHUB"  # CAMBIAR ESTO
STACK_DIR="/opt/stacks"

echo -e "${YELLOW}📦 Actualizando sistema...${NC}"
apt-get update
apt-get upgrade -y

echo -e "${YELLOW}🐳 Instalando Docker...${NC}"
if ! command -v docker &> /dev/null; then
    curl -fsSL https://get.docker.com -o get-docker.sh
    sh get-docker.sh
    rm get-docker.sh
    echo -e "${GREEN}✅ Docker instalado correctamente${NC}"
else
    echo -e "${GREEN}✅ Docker ya está instalado${NC}"
fi

echo -e "${YELLOW}🔧 Iniciando Docker Swarm...${NC}"
if ! docker info | grep -q "Swarm: active"; then
    docker swarm init
    echo -e "${GREEN}✅ Docker Swarm inicializado${NC}"
else
    echo -e "${GREEN}✅ Docker Swarm ya está activo${NC}"
fi

echo -e "${YELLOW}🌐 Creando red de Traefik...${NC}"
if ! docker network ls | grep -q "traefik-public"; then
    docker network create --driver=overlay traefik-public
    echo -e "${GREEN}✅ Red traefik-public creada${NC}"
else
    echo -e "${GREEN}✅ Red traefik-public ya existe${NC}"
fi

echo -e "${YELLOW}📁 Creando directorios necesarios...${NC}"
mkdir -p $STACK_DIR
mkdir -p /opt/traefik/acme
echo -e "${GREEN}✅ Directorios creados${NC}"

echo -e "${YELLOW}🔐 Configurando variables de entorno...${NC}"
if ! grep -q "GITHUB_USERNAME" /etc/environment; then
    echo "GITHUB_USERNAME=$GITHUB_USERNAME" >> /etc/environment
    export GITHUB_USERNAME=$GITHUB_USERNAME
    echo -e "${GREEN}✅ Variable GITHUB_USERNAME configurada${NC}"
else
    echo -e "${GREEN}✅ Variable GITHUB_USERNAME ya existe${NC}"
fi

echo -e "${YELLOW}🔒 Configurando firewall...${NC}"
ufw allow 1987/tcp
ufw allow 80/tcp
ufw allow 443/tcp
ufw allow 2377/tcp
ufw allow 7946/tcp
ufw allow 7946/udp
ufw allow 4789/udp
echo "y" | ufw enable
echo -e "${GREEN}✅ Firewall configurado${NC}"

echo -e "${YELLOW}📋 Creando archivo de stack de Traefik...${NC}"
cat > /opt/stacks/traefik-stack.yml << 'EOF'
version: '3.8'

services:
  traefik:
    image: traefik:v2.10
    command:
      - "--api.dashboard=true"
      - "--providers.docker.swarmMode=true"
      - "--providers.docker.exposedbydefault=false"
      - "--entrypoints.web.address=:80"
      - "--entrypoints.websecure.address=:443"
      - "--certificatesresolvers.letsencrypt.acme.email=admin@byronrm.com"
      - "--certificatesresolvers.letsencrypt.acme.storage=/acme/acme.json"
      - "--certificatesresolvers.letsencrypt.acme.httpchallenge.entrypoint=web"
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock:ro
      - /opt/traefik/acme:/acme
    networks:
      - traefik-public
    deploy:
      placement:
        constraints:
          - node.role == manager
      labels:
        - "traefik.enable=true"
        - "traefik.http.routers.http-catchall.rule=hostregexp(`{host:.+}`)"
        - "traefik.http.routers.http-catchall.entrypoints=web"
        - "traefik.http.routers.http-catchall.middlewares=redirect-to-https"
        - "traefik.http.middlewares.redirect-to-https.redirectscheme.scheme=https"

networks:
  traefik-public:
    external: true
EOF

echo -e "${GREEN}✅ Archivo de Traefik creado${NC}"

echo -e "${YELLOW}🚀 Desplegando Traefik...${NC}"
docker stack deploy -c /opt/stacks/traefik-stack.yml traefik-stack
echo -e "${GREEN}✅ Traefik desplegado${NC}"

echo -e "${YELLOW}⏳ Esperando que Traefik esté listo...${NC}"
sleep 15

echo ""
echo "================================================"
echo -e "${GREEN}✅ Configuración completada exitosamente!${NC}"
echo "================================================"
echo ""
echo "📝 Próximos pasos:"
echo ""
echo "1. Sube el archivo pilataxi-stack.yml al VPS:"
echo "   scp -P 1987 pilataxi-stack.yml user@vps-ip:$STACK_DIR/"
echo ""
echo "2. Configura los secrets en GitHub:"
echo "   - VPS_HOST: La IP de este servidor"
echo "   - VPS_USERNAME: $USER"
echo "   - VPS_SSH_KEY: Tu clave SSH privada"
echo "   (El puerto 1987 está configurado en el workflow)"
echo ""
echo "3. Configura el DNS:"
echo "   Tipo A: pilataxi -> [IP de este servidor]"
echo ""
echo "4. Haz push a la rama pilataxi para iniciar el despliegue"
echo ""
echo "================================================"
