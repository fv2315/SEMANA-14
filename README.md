# Product Service - Semana 14

API REST de productos desarrollada con Django 5 y Django REST Framework para
la práctica de contenedorización de la Universidad Nacional del Centro del
Perú.

> **Nota de autoría:** la guía solicita que el estudiante redacte manualmente
> al menos el 80% del `Dockerfile`, `docker-compose.yml` y la configuración de
> salud. El `Dockerfile` fue redactado manualmente; Compose y el endpoint de
> salud se completaron con asistencia de IA a solicitud del estudiante. Revise
> y adapte esos archivos si su evaluación exige demostrar autoría manual.

## Requisitos

- Python 3.11 o superior
- Docker Desktop y Docker Compose v2 para completar la parte de contenedores
- Git

## Estructura

```text
.
├── .dockerignore
├── .env.example
├── .gitignore
├── api/
│   ├── apps.py
│   ├── health.py
│   ├── migrations/
│   │   └── 0001_initial.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── docker-compose.yml
├── Dockerfile
├── manage.py
├── product_service/
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── requirements.txt
```

## Paso 1: ejecutar Django localmente

Desde la raíz del repositorio:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

El modo local usa SQLite por defecto para desarrollo y pruebas. No se debe
usar SQLite en el despliegue de la práctica; configura `DB_ENGINE` y las
variables `DB_*` para PostgreSQL. La migración inicial ya está incluida; para
crear las tablas y aplicar migraciones pendientes:

```powershell
python manage.py migrate
```

Después de cambiar los modelos, genera una nueva migración con
`python manage.py makemigrations api` y aplícala con `python manage.py migrate`.

Para validar el proyecto y sus pruebas:

```powershell
python manage.py check
python manage.py test api
```

Las pruebas incluyen casos para la respuesta saludable del endpoint `/health/`,
el comportamiento cuando la base de datos no está disponible y el rechazo de
otros métodos HTTP.

## Paso 2: Dockerfile multi-stage

El `Dockerfile` usa dos etapas basadas en `python:3.11-slim`. La etapa
`builder` copia primero `requirements.txt` e instala dependencias con
`--no-cache-dir`; `runtime` copia solo lo instalado y el código, ejecuta como
`app` no-root y arranca con Gunicorn. El `HEALTHCHECK` se añade en el Paso 4,
cuando exista `/health/`.

Construcción y validación del usuario final:

```powershell
docker build --tag semana14-product-service:step2 .
docker image inspect --format 'Usuario: {{.Config.User}}' semana14-product-service:step2
docker run --rm --entrypoint id semana14-product-service:step2
```

Resultado validado: usuario `app`, UID 100, grupo `app`, GID 101. El
`.dockerignore` excluye archivos locales y metadatos de Git.

## Despliegue con Docker Compose

Compose define dos servicios:

- `web`: Django/Gunicorn, variables desde `.env`, endpoint de salud y puerto
  HTTP publicado en un puerto libre del host.
- `db`: PostgreSQL 16, credenciales leídas del `.env`, volumen persistente y
  `pg_isready` como comprobación de salud.

Ambos servicios usan la red privada de Compose; PostgreSQL no publica su puerto
al host. Crea el archivo local de variables y cambia la clave y contraseñas de
ejemplo:

```powershell
Copy-Item .env.example .env
docker compose config
docker compose up --build -d
docker compose exec web python manage.py migrate --noinput
docker compose ps
```

`.env` está ignorado por Git: no lo subas ni compartas sus valores. Después de
que los servicios estén activos, Compose asigna un puerto host libre al
contenedor web:

```powershell
docker compose port web 8000
```

Usa el puerto mostrado para probar `http://localhost:<puerto>/api/products/` y
`http://localhost:<puerto>/health/`. También puedes inspeccionar los servicios,
logs y recursos:

```powershell
docker compose ps
docker compose logs web
docker stats --no-stream
```

Para ejecutar dos réplicas web:

```powershell
docker compose up --build -d --scale web=2
docker compose ps
```

El puerto publicado usa asignación dinámica del host para evitar colisiones al
escalar. Para detener y eliminar contenedores sin borrar el volumen de datos:

```powershell
docker compose down
```

## Arquitectura

```mermaid
flowchart LR
    Client[Cliente / Postman] -->|HTTP puerto host dinámico| Web[Django + DRF + Gunicorn]
    Web -->|Red privada, puerto 5432| DB[(PostgreSQL 16)]
    DB --- Volume[(Volumen persistente)]
```

El cliente solo accede a `web`. La base de datos permanece en la red privada de
Compose, no publica un puerto en el host y conserva sus datos en un volumen
nombrado.

## API disponible

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/products/` | Lista productos paginados |
| POST | `/api/products/` | Crea un producto |
| GET | `/api/products/{id}/` | Obtiene un producto |
| PUT/PATCH | `/api/products/{id}/` | Actualiza un producto |
| DELETE | `/api/products/{id}/` | Elimina un producto |
| GET | `/health/` | Comprueba la conexión a la base de datos y el estado del servicio |

Una respuesta saludable es `{"status":"ok","database":"ok"}` con HTTP 200. Si la
base de datos no responde, devuelve HTTP 503 sin exponer detalles internos.

Campos del producto: `name`, `price`, `stock` y `category`. `price` no admite
valores negativos; los campos de identificación y fechas son de solo lectura.

## Decisiones técnicas

- SQLite queda como valor predeterminado únicamente para desarrollo local;
  PostgreSQL se selecciona con `DB_ENGINE` y las variables de entorno `DB_*`.
- Las credenciales y la clave de Django se obtienen del entorno. `.env` está
  ignorado por Git y `.env.example` contiene solo valores de muestra.
- Si `DJANGO_DEBUG=False`, el arranque falla explícitamente cuando falta
  `DJANGO_SECRET_KEY`, en lugar de usar la clave de desarrollo.
- `ModelViewSet` y `DefaultRouter` proporcionan las operaciones REST CRUD
  estándar. La respuesta de lista usa paginación de 20 registros.
- `Product` usa precio decimal y stock entero no negativo. Las fechas de
  creación y actualización son administradas por Django.
- El contenedor ejecuta Gunicorn como usuario no-root. Los health checks
  comprueban tanto PostgreSQL (`pg_isready`) como la aplicación (`/health/`).
- El puerto publicado por Compose es dinámico para permitir escalar `web` sin
  conflictos; el puerto efectivo se consulta con `docker compose port`.

Para consultar la API desde Windows sin instalar Postman, sustituye el puerto
de host por el que devolvió el comando anterior:

```powershell
curl.exe http://localhost:<puerto>/health/
curl.exe http://localhost:<puerto>/api/products/
```

## Evidencias para la entrega

Incluye capturas reales, tomadas después de ejecutar cada paso:

- Proyecto Django funcionando localmente.
- `Dockerfile` y `docker-compose.yml` completos.
- Respuesta de `/health/` y `GET /api/products/`.
- `docker compose ps`, `docker compose logs web` y `docker stats`.

No agregues capturas simuladas ni afirmes validaciones que no ejecutaste.
El registro de validación local y el checklist de evidencias están en
[`EVIDENCIAS.md`](EVIDENCIAS.md).
