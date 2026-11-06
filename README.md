# TP Integrador - DevOps Lab 2

Proyecto integrador del laboratorio 2 de DevOps.

## Contenido del repositorio

- `docker-compose.yml` - orquesta los servicios del proyecto.
- `cipo-pack-apache/` - paquete web servido por Apache.
- `cipo-pack-ngix/` - paquete web servido por Nginx.
- `gestion_vehiculos/` - aplicación Python (Flet) para gestión de vehículos.
- `.env.example` - ejemplo de variables de entorno (token del túnel).

## Requisitos

- Docker
- Docker Compose
- Cuenta de Cloudflare con el dominio agregado (para publicar por túnel)

## Uso local

Desde la carpeta raíz del proyecto:

```bash
cp .env.example .env   # completar CLOUDFLARE_TUNNEL_TOKEN
docker compose up -d --build
```

Servicios publicados solo en localhost:

- Nginx: http://127.0.0.1:9000
- Apache: http://127.0.0.1:9001
- Flet: http://127.0.0.1:9003

Para detener los contenedores:

```bash
docker compose down
```

## Cloudflare Tunnel

El túnel se administra desde el dashboard de Cloudflare Zero Trust
(Networks > Tunnels). El conector se ejecuta como servicio opcional del
compose, dentro del perfil `tunnel`:

```bash
docker compose --profile tunnel up -d
```

Configurar antes el token en `.env`:

```bash
CLOUDFLARE_TUNNEL_TOKEN=...
```

Hostnames públicos sugeridos:

| Hostname | Servicio interno |
|---|---|
| `nginx.<dominio>` | `http://web-nginx:80` |
| `apache.<dominio>` | `http://web-apache:80` |
| `flet.<dominio>` | `http://web-flet:8088` |

## Seguridad

- No commitear `.env` ni tokens de Cloudflare.
- El token del túnel es una credencial: si se filtró, borrar el túnel y crear uno nuevo.
- Los puertos de los contenedores se publican solo en `127.0.0.1`; el túnel es saliente y no requiere abrir puertos en el router.

## Buenas prácticas

- No subir archivos binarios pesados ni copias de respaldo innecesarias.
- Mantener `README.md` actualizado con la forma de ejecutar el proyecto.
- Ignorar archivos generados automáticamente y archivos temporales.
