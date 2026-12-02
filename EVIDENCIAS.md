# Evidencias del ejercicio desarrollado

**Universidad:** Universidad Nacional del Centro del Perú
**Facultad:** Ingeniería de Sistemas
**Asignatura:** Desarrollo de Aplicaciones Web (IS093A)
**Unidad:** II - Desarrollo Web Fullstack
**Práctica:** Semana 14 - Contenedorización de aplicaciones Django
**Apellidos y nombres:** ______________________________________________
**Repositorio:** https://github.com/fv2315/SEMANA-14
**Fecha de validación local:** 02/12/2026

> **Estado honesto de la entrega:** los pasos 1 y 2 se ejecutaron y validaron
> localmente; Compose, PostgreSQL y `/health/` también se ejecutaron en Docker
> y respondieron correctamente en esta sesión. El `Dockerfile` fue redactado
> manualmente; Compose y el endpoint de salud se implementaron con asistencia
> de IA a solicitud del estudiante. La guía exige autoría manual de al menos el
> 80% de esos archivos, por lo que el estudiante debe revisarlos y adaptarlos
> si la evaluación requiere acreditar ese proceso. No se incluyen capturas
> simuladas.

## 1. Capturas de pantalla de cada paso realizado

| Paso | Evidencia solicitada | Estado y evidencia |
|---|---|---|
| 1 | Estructura Django funcionando con `runserver` | **Realizado y capturado en esta sesión.** Django corre en `http://127.0.0.1:8000`; la captura adjunta muestra `GET /api/products/`, `HTTP 200 OK` y lista vacía. |
| 2 | `Dockerfile` multi-stage y usuario no-root | **Realizado y capturado en esta sesión.** La imagen `semana14-product-service:step2` se construyó; `docker image inspect` mostró usuario `app` y `docker run --entrypoint id` confirmó UID 100 / GID 101. La captura del archivo en VS Code está adjunta a esta conversación. |
| 3 | `docker-compose.yml` con servicios `web` y `db` | **Implementado y validado.** `docker compose config --quiet` pasó; `web` y `db` ejecutaron en la red `product-network`, con volumen PostgreSQL. La configuración está en el repositorio; falta guardar una captura de pantalla local. |
| 4 | `/health/` respondiendo correctamente | **Implementado y validado.** `GET /health/` devolvió HTTP 200 `{"status": "ok", "database": "ok"}` y el contenedor `web` llegó a estado `healthy`. Falta guardar una captura local. |
| 5 | Aplicación ejecutándose con `docker compose up` | **Implementado y validado.** `docker compose up -d` inició ambos servicios; PostgreSQL y `web` reportaron estado `healthy`, y se aplicaron las migraciones. Falta guardar una captura local. |

**Captura obtenida:** la vista navegable de Django REST Framework para
`GET /api/products/` se adjuntó a esta conversación. Guarda una copia local en
`evidencias/api-products.png` para incluirla en la entrega de GitHub.
La captura del `Dockerfile` multi-stage y del usuario no-root también se
adjuntó aquí; guarda una copia local en `evidencias/dockerfile.png`.
Guarda además capturas reales de Compose, `/health/` y `docker compose up` en
`evidencias/compose.png`, `evidencias/health.png` y `evidencias/compose-up.png`.

## 2. Capturas de validación

| Validación requerida | Estado | Comando / resultado |
|---|---|---|
| Construcción de imagen y usuario final non-root | **Aprobado** | `docker build --tag semana14-product-service:step2 .`; usuario `app`; `id` devolvió UID 100 y GID 101. |
| `docker compose config --quiet` | **Aprobado** | Configuración validada sin errores; servicios `db` y `web`. |
| `docker compose ps` con servicios activos | **Aprobado** | `db` y dos réplicas `web` en ejecución y saludables; cada réplica recibió un puerto host dinámico. |
| JSON de `/health/` | **Aprobado** | Con PostgreSQL disponible, `GET /health/` devolvió HTTP 200 y `{"status": "ok", "database": "ok"}`; con DB detenida devolvió HTTP 503; al restaurarla volvió a HTTP 200. |
| `docker stats` | **Aprobado; falta captura gráfica** | `docker stats --no-stream` mostró uso de CPU/memoria para `web-1`, `web-2` y `db` mientras los tres contenedores estaban activos. |
| Postman: `GET /api/products/` | **API validada por HTTP** | `GET /api/products/` devolvió HTTP 200 y `{"count":0,"next":null,"previous":null,"results":[]}` desde el contenedor. Falta la captura solicitada desde Postman. |
| `docker compose logs web` | **Aprobado** | Gunicorn inició correctamente; los registros muestran solicitudes HTTP 200 de `/health/` y `/api/products/`. |

## 3. Entregables del repositorio GitHub

Repositorio público: <https://github.com/fv2315/SEMANA-14>

| Entregable | Estado |
|---|---|
| Código Django, modelo `Product`, serializer, viewset y rutas REST | Incluido |
| Migración inicial del modelo | Incluida |
| Pruebas automatizadas de la API y salud | Incluidas; 5 pruebas aprobadas |
| `Dockerfile` multi-stage y non-root | Incluido; construido y verificado localmente |
| `docker-compose.yml` funcional | Incluido; configuración validada y servicios iniciados |
| `.env.example` | Incluido; usa valores de ejemplo |
| `.dockerignore` | Incluido |
| `.gitignore` | Incluido; excluye `.env`, bases SQLite y artefactos Python |
| README con instalación, arquitectura, endpoints y decisiones | Incluido en [`README.md`](README.md) |
| Endpoint `/health/` y `HEALTHCHECK` | Incluidos; endpoint y contenedor verificados como saludables |
| Evidencias Docker reales | Validaciones ejecutadas; guardar capturas gráficas del terminal/Postman para adjuntarlas a la entrega |

No se debe subir `.env`, `db.sqlite3`, `__pycache__/`, `.venv/` ni `venv/`.

## 4. Enlace público del repositorio

<https://github.com/fv2315/SEMANA-14>

## Registro de ejecución local

Entorno utilizado: Python 3.12.10, Django 5.2.3 y Django REST Framework.

Comandos ejecutados:

```powershell
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
python manage.py check
python manage.py test api
```

Resultados observados:

```text
System check identified no issues (0 silenced).
Ran 5 tests
OK
GET /api/products/ -> HTTP 200
{"count":0,"next":null,"previous":null,"results":[]}
```

Docker Engine 29.10.1 está disponible en el contexto `desktop-linux`. La imagen
del Paso 2 se construyó y su usuario non-root se verificó. Compose inició
PostgreSQL 16 y Django/Gunicorn, aplicó las migraciones y validó la conexión de
la base de datos con `/health/`. `GET /api/products/` también respondió HTTP
200. Se probaron dos réplicas `web` saludables y una caída/restauración de DB,
que produjo HTTP 503 y luego HTTP 200 como se esperaba. `docker stats` mostró
las tres instancias activas. Las capturas gráficas de terminal/Postman siguen
pendientes; no se afirman como realizadas.
