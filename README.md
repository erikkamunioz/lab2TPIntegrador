# TP Integrador - DevOps Lab 2

Proyecto integrador del laboratorio 2 de DevOps.

## Contenido del repositorio

- `docker-compose.yml` - orquesta los servicios del proyecto.
- `cipo-pack-apache/` - paquete web servido por Apache.
- `cipo-pack-ngix/` - paquete web servido por Nginx.
- `gestion_vehiculos/` - aplicación Python para gestión de vehículos.
- `cloudflared-config.yml` - configuración de Cloudflare Tunnel.
- `links.txt` - enlaces relevantes.

## Estructura del proyecto

- `cipo-pack-apache/`
  - `Dockerfile`
  - `cipo-pack/` (archivos web)
- `cipo-pack-ngix/`
  - `Dockerfile`
  - `cipo-pack/` (archivos web)
- `gestion_vehiculos/`
  - `Dockerfile`
  - `main.py`
  - `tipos_vehiculos.py`
  - `vehiculo.py`

## Requisitos

- Docker
- Docker Compose
- Python 3.x (para ejecutar la app localmente sin Docker si se desea)

## Uso con Docker Compose

Desde la carpeta raíz del proyecto:

```bash
docker compose up --build
```

Para detener los contenedores:

```bash
docker compose down
```

## Buenas prácticas

- No subir archivos binarios pesados ni copias de respaldo innecesarias.
- Mantener `README.md` actualizado con la forma de ejecutar el proyecto.
- Ignorar archivos generados automáticamente y archivos temporales.

## Notas

Si prefieres mantener la documentación en el repositorio, puedes agregar `Informe.pdf` y la presentación, pero es recomendable no versionar archivos binarios muy grandes cuando no es necesario.
