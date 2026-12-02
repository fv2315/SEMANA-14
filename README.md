# Product Service - Semana 14

API REST de productos desarrollada con Django 5 y Django REST Framework para
la práctica de contenedorización de la Universidad Nacional del Centro del
Perú.

> **Participación manual requerida:** la guía de laboratorio exige que el
> estudiante redacte manualmente al menos el 80% del `Dockerfile`,
> `docker-compose.yml` y la configuración de salud. Esos archivos y el
> endpoint `/health/` se dejan pendientes deliberadamente para que los
> completes y comprendas antes de presentar la práctica. No se afirma que el
> despliegue Docker esté validado. Este entorno de trabajo tampoco cuenta con
> Docker instalado.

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
│   ├── migrations/
│   │   └── 0001_initial.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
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

## Paso 2: completar Dockerfile manualmente

Redacta el `Dockerfile` siguiendo la guía y valida que tenga, como mínimo:

1. Etapas `builder` y `runtime` usando `python:3.11-slim`.
2. Copia de `requirements.txt` e instalación con `--no-cache-dir` antes del
   código para aprovechar la caché.
3. Usuario de ejecución no-root y `WORKDIR` explícito.
4. Copia solo de los archivos requeridos; no incluyas `.venv/`, `.git/` ni
   `__pycache__/`.
5. Puerto 8000, `HEALTHCHECK` y arranque con Gunicorn, nunca `runserver`.

Utiliza `.dockerignore` para excluir archivos locales. Antes de continuar,
comprueba la identidad del proceso en la imagen y que la aplicación arranque
con el comando de producción elegido.

## Paso 3: completar Docker Compose manualmente

Escribe `docker-compose.yml` con dos servicios:

- `web`: Django, variables desde `.env`, puerto HTTP publicado y dependencia
  de disponibilidad de la base de datos.
- `db`: PostgreSQL 15, credenciales leídas desde `.env`, volumen persistente y
  comprobación de salud local.

Conecta ambos servicios a una red interna y no publiques el puerto de
PostgreSQL al host. Crea tu archivo local a partir de la plantilla:

```powershell
Copy-Item .env.example .env
```

Edita `.env` con una clave secreta y contraseñas propias. No lo agregues a Git.
Los valores de `.env.example` son marcadores de posición, no credenciales de
producción.

## Paso 4: implementar el endpoint de salud manualmente

Añade `/health/` en `api/health.py` y enlázalo desde `product_service/urls.py`.
Debe comprobar una conexión real a la base de datos mediante la conexión de
Django, responder JSON con estado HTTP 200 solo cuando la consulta/conexión
funcione y devolver un estado no exitoso si PostgreSQL no está disponible.
No expongas credenciales ni detalles internos de la excepción en la respuesta.
Después, conecta esa ruta a la instrucción `HEALTHCHECK` del `Dockerfile`.

## Paso 5: desplegar y validar

Cuando hayas redactado los archivos anteriores:

```powershell
docker compose config
docker compose up --build
```

En otra terminal, valida los servicios y endpoints:

```powershell
docker compose ps
curl.exe http://localhost:8000/api/products/
curl.exe http://localhost:8000/health/
docker compose logs web
docker stats
```

Para probar el escalado solicitado por la guía:

```powershell
docker compose up --build --scale web=2
```

Si vas a escalar `web`, evita fijar el mismo puerto de host para cada réplica;
documenta y resuelve ese detalle de publicación antes de validar el comando.

## Arquitectura

```mermaid
flowchart LR
    Client[Cliente / Postman] -->|HTTP :8000| Web[Django + DRF + Gunicorn]
    Web -->|Red interna, puerto 5432| DB[(PostgreSQL 15)]
    DB --- Volume[(Volumen persistente)]
```

El cliente solo accede a `web`. La base de datos permanece en la red privada de
Compose y conserva sus datos en un volumen nombrado.

## API disponible

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/products/` | Lista productos paginados |
| POST | `/api/products/` | Crea un producto |
| GET | `/api/products/{id}/` | Obtiene un producto |
| PUT/PATCH | `/api/products/{id}/` | Actualiza un producto |
| DELETE | `/api/products/{id}/` | Elimina un producto |
| GET | `/health/` | Pendiente de implementación manual según la guía |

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
- El contenedor debe ejecutar Gunicorn como usuario no-root; la configuración
  de imagen, Compose y health check queda para su elaboración manual.

## Evidencias para la entrega

Incluye capturas reales, tomadas después de ejecutar cada paso:

- Proyecto Django funcionando localmente.
- Tu `Dockerfile` y `docker-compose.yml` completos.
- Respuesta de `/health/` y `GET /api/products/`.
- `docker compose ps`, `docker compose logs web` y `docker stats`.

No agregues capturas simuladas ni afirmes validaciones que no ejecutaste.
El registro de validación local y el checklist de evidencias están en
[`EVIDENCIAS.md`](EVIDENCIAS.md).
