# Evidencias del ejercicio desarrollado

**Universidad:** Universidad Nacional del Centro del Perú
**Facultad:** Ingeniería de Sistemas
**Asignatura:** Desarrollo de Aplicaciones Web (IS093A)
**Unidad:** II - Desarrollo Web Fullstack
**Práctica:** Semana 14 - Contenedorización de aplicaciones Django
**Apellidos y nombres:** ______________________________________________
**Repositorio:** https://github.com/fv2315/SEMANA-14
**Fecha de validación local:** 02/12/2026

> **Estado honesto de la entrega:** se ejecutó y validó Django localmente. En el
> entorno de trabajo no está disponible el comando Docker, por lo que no se
> ejecutaron Compose, PostgreSQL, el endpoint `/health/` ni las comprobaciones
> de contenedores. La guía también requiere que el estudiante escriba
> manualmente al menos el 80% del `Dockerfile`, `docker-compose.yml` y la
> configuración de salud. Esos elementos se deben completar y evidenciar antes
> de presentar el ejercicio como terminado. No se incluyen capturas simuladas.

## 1. Capturas de pantalla de cada paso realizado

| Paso | Evidencia solicitada | Estado y evidencia |
|---|---|---|
| 1 | Estructura Django funcionando con `runserver` | **Realizado.** Se ejecutó Django en `http://127.0.0.1:8000` y la API respondió. La captura del navegador muestra `GET /api/products/` con `HTTP 200 OK` y lista vacía. |
| 2 | `Dockerfile` multi-stage y usuario no-root | **Pendiente.** Redactar manualmente el archivo, construir la imagen y capturar el archivo y la validación del usuario final. |
| 3 | `docker-compose.yml` con servicios `web` y `db` | **Pendiente.** Redactar manualmente Compose y capturarlo junto con su configuración validada. |
| 4 | `/health/` respondiendo correctamente | **Pendiente.** Implementar el endpoint y verificarlo contra PostgreSQL; capturar respuesta JSON HTTP 200 con la base disponible. |
| 5 | Aplicación ejecutándose con `docker compose up` | **Pendiente.** Requiere Docker Desktop/Compose; capturar terminal con los servicios iniciados. |

**Captura obtenida:** la vista navegable de Django REST Framework para
`GET /api/products/` se mostró durante la validación de esta sesión. Guardar una
captura local propia en `evidencias/api-products.png` antes de entregar.

## 2. Capturas de validación

| Validación requerida | Estado | Comando / resultado |
|---|---|---|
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
| `Dockerfile` multi-stage y non-root | Pendiente de redacción manual |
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

Docker no está instalado/disponible en el entorno de ejecución, por lo cual no
se reporta como exitosa ninguna validación de imagen, Compose, PostgreSQL,
health check o métricas de contenedores.
