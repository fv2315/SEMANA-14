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
> localmente. Docker Desktop responde en el contexto `desktop-linux`. Compose,
> PostgreSQL y el endpoint `/health/` aún no se han implementado ni validado.
> La guía requiere que el estudiante escriba manualmente al menos el 80% del
> `Dockerfile`, `docker-compose.yml` y la configuración de salud. No se incluyen
> capturas simuladas.

## 1. Capturas de pantalla de cada paso realizado

| Paso | Evidencia solicitada | Estado y evidencia |
|---|---|---|
| 1 | Estructura Django funcionando con `runserver` | **Realizado y capturado en esta sesión.** Django corre en `http://127.0.0.1:8000`; la captura adjunta muestra `GET /api/products/`, `HTTP 200 OK` y lista vacía. |
| 2 | `Dockerfile` multi-stage y usuario no-root | **Realizado y capturado en esta sesión.** La imagen `semana14-product-service:step2` se construyó; `docker image inspect` mostró usuario `app` y `docker run --entrypoint id` confirmó UID 100 / GID 101. La captura del archivo en VS Code está adjunta a esta conversación. |
| 3 | `docker-compose.yml` con servicios `web` y `db` | **Pendiente.** Redactar manualmente Compose y capturarlo junto con su configuración validada. |
| 4 | `/health/` respondiendo correctamente | **Pendiente.** Implementar el endpoint y verificarlo contra PostgreSQL; capturar respuesta JSON HTTP 200 con la base disponible. |
| 5 | Aplicación ejecutándose con `docker compose up` | **Pendiente.** Requiere Docker Desktop/Compose; capturar terminal con los servicios iniciados. |

**Captura obtenida:** la vista navegable de Django REST Framework para
`GET /api/products/` se adjuntó a esta conversación. Guarda una copia local en
`evidencias/api-products.png` para incluirla en la entrega de GitHub.
La captura del `Dockerfile` multi-stage y del usuario no-root también se
adjuntó aquí; guarda una copia local en `evidencias/dockerfile.png`.

## 2. Capturas de validación

| Validación requerida | Estado | Comando / resultado |
|---|---|---|
| Construcción de imagen y usuario final non-root | **Aprobado** | `docker build --tag semana14-product-service:step2 .`; usuario `app`; `id` devolvió UID 100 y GID 101. |
| `docker compose ps` con servicios activos | Pendiente | Requiere completar Compose y ejecutar Docker. |
| JSON de `/health/` | Pendiente | El endpoint aún no está implementado. |
| `docker stats` | Pendiente | Requiere contenedores en ejecución. |
| Postman: `GET /api/products/` | **API validada** | `GET http://127.0.0.1:8000/api/products/` devolvió HTTP 200 y `{"count":0,"next":null,"previous":null,"results":[]}`. Capturar en Postman cuando se realice esa prueba. |
| `docker compose logs web` | Pendiente | Requiere completar Compose y ejecutar Docker. |

## 3. Entregables del repositorio GitHub

Repositorio público: <https://github.com/fv2315/SEMANA-14>

| Entregable | Estado |
|---|---|
| Código Django, modelo `Product`, serializer, viewset y rutas REST | Incluido |
| Migración inicial del modelo | Incluida |
| Pruebas automatizadas de la API | Incluidas; 2 pruebas aprobadas |
| `Dockerfile` multi-stage y non-root | Incluido; construido y verificado localmente |
| `docker-compose.yml` funcional | Pendiente de redacción manual |
| `.env.example` | Incluido; usa valores de ejemplo |
| `.dockerignore` | Incluido |
| `.gitignore` | Incluido; excluye `.env`, bases SQLite y artefactos Python |
| README con instalación, arquitectura, endpoints y decisiones | Incluido en [`README.md`](README.md) |
| Evidencias Docker reales | Pendientes de ejecutar y capturar |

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
Ran 2 tests
OK
GET /api/products/ -> HTTP 200
{"count":0,"next":null,"previous":null,"results":[]}
```

Docker Engine 29.10.1 está disponible en el contexto `desktop-linux`. La imagen
del Paso 2 se construyó y su usuario non-root se verificó. No se reporta como
exitosa ninguna validación de Compose, PostgreSQL, health check ni métricas de
contenedores.
