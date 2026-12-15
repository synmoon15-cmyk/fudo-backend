# Bitácora de uso de IA — Fudo REST (Back-End Django + JWT)

**Asignatura:** Programación Back End (TI3041) — INACAP
**Evaluación:** Sumativa Final, Hito 4
**Herramienta de IA utilizada:** Claude (Anthropic)
**Formato de los prompts:** RTCF (Rol, Tarea, Contexto, Formato)

> Esta bitácora resume los prompts principales que usé durante el proyecto, escritos en formato RTCF.
> Cada entrada incluye qué obtuve y cómo lo verifiqué. El código lo probé yo con el front-end en Vite
> antes de entregarlo.

---

## Prompt 1 — Preparación del entorno

- **Rol:** Actúa como un instructor de desarrollo back-end con Python y Django.
- **Tarea:** Guíame paso a paso para instalar y configurar todo lo necesario desde cero.
- **Contexto:** Formateé mi PC con Windows y quedó sin software. Necesito Python, Git, Node.js y VS Code
  para el proyecto Fudo REST, que usa Django, Django REST Framework, SimpleJWT, django-cors-headers y Pillow.
- **Formato:** Pasos numerados, con los comandos de PowerShell y qué resultado esperar en cada uno.

**Resultado:** Instalé Python 3.13, Git, Node.js y VS Code. Creé el entorno virtual `.venv`, instalé los
cuatro paquetes de la rúbrica y generé `requirements.txt`.
**Verificación:** `python --version`, `git --version`, `node -v` y `python manage.py runserver` funcionando.

---

## Prompt 2 — Configuración de `settings.py`

- **Rol:** Actúa como un ingeniero back-end senior experto en Django REST Framework.
- **Tarea:** Indícame qué agregar en `settings.py` para registrar las apps, CORS, archivos media y JWT.
- **Contexto:** El README del front-end (Vite, puerto 5173) exige `corsheaders` como primer middleware,
  los orígenes `http://localhost:5173` y `http://127.0.0.1:5173`, `MEDIA_URL`/`MEDIA_ROOT` y
  `JWTAuthentication` como autenticación por defecto.
- **Formato:** Fragmentos de código listos para pegar, indicando en qué parte exacta del archivo va cada uno.

**Resultado:** Configuré `INSTALLED_APPS`, `MIDDLEWARE`, `CORS_ALLOWED_ORIGINS`, `MEDIA_*` y `REST_FRAMEWORK`.
**Verificación:** `python manage.py check` sin errores.

---

## Prompt 3 — Modelos y migraciones

- **Rol:** Actúa como un diseñador de bases de datos relacionales con Django ORM.
- **Tarea:** Escribe los modelos `CategoriaMenu`, `Plato` e `InfoRestaurante`.
- **Contexto:** `Plato` es hijo de `CategoriaMenu` (clave foránea con `CASCADE` y `related_name='platos'`);
  `InfoRestaurante` es independiente. Los nombres de campo deben coincidir con el contrato JSON del front-end.
- **Formato:** Código de `models.py` completo y los comandos `makemigrations` y `migrate`.

**Resultado:** Tres modelos creados y migración `0001_initial` aplicada.
**Verificación:** `python manage.py showmigrations menu` muestra `[X] 0001_initial`. Tuve un problema al
inicio porque no había guardado `models.py`; lo detecté porque `makemigrations` decía "No changes detected".

---

## Prompt 4 — Serializadores y validaciones

- **Rol:** Actúa como un experto en Django REST Framework.
- **Tarea:** Crea los serializadores `ModelSerializer` de los tres modelos, con validaciones de negocio.
- **Contexto:** `PlatoSerializer` debe incluir `categoria_nombre` con `ReadOnlyField`, validar que el
  precio sea mayor que 0 y rechazar códigos que contengan el sufijo reservado `-TST`. La imagen debe
  entregarse como URL completa.
- **Formato:** Archivo `serializers.py` completo.

**Resultado:** `CategoriaMenuSerializer`, `PlatoSerializer` e `InfoRestauranteSerializer`.
**Verificación:** Desde el front-end, un precio `0` devuelve "El precio debe ser mayor que 0" y un
código `PLT-TST-01` devuelve el error del sufijo reservado. El JSON de `/api/platos/` trae la URL de la
imagen y `categoria_nombre`.

---

## Prompt 5 — Vistas, rutas y endpoints

- **Rol:** Actúa como un ingeniero back-end que construye APIs REST seguras con JWT.
- **Tarea:** Crea las vistas y las rutas para el contrato de la API.
- **Contexto:** Lecturas públicas en `/api/restaurante/`, `/api/categorias/` y `/api/platos/`;
  `POST`, `PATCH` y `DELETE` de platos solo con `Authorization: Bearer`; tokens en `/api/token/` y
  `/api/token/refresh/`; archivos media servidos en desarrollo.
- **Formato:** Código de `views.py` y `config/urls.py` completos.

**Resultado:** `CategoriaViewSet` (solo lectura), `PlatoViewSet` (`ModelViewSet`) y `RestauranteView`,
más las rutas de JWT y media.
**Verificación:** Con el front-end: inicio de sesión en "Acceso Cocina", cambio de disponibilidad
(`PATCH`), creación con imagen (`POST`) y eliminación (`DELETE`). Con `curl`, un `POST` sin token
devuelve `401 Unauthorized`.

---

## Prompt 6 — Revisión contra la rúbrica y entrega

- **Rol:** Actúa como un evaluador que revisa un proyecto contra una rúbrica.
- **Tarea:** Revisa mi repositorio e indica qué falta para obtener el puntaje máximo.
- **Contexto:** Adjunté la rúbrica oficial (12 indicadores, 70 puntos) y el código del back-end.
- **Formato:** Tabla por indicador, con lo que cumple y lo que falta.

**Resultado:** Detectó que faltaba hacer commit de los archivos nuevos, subir el repositorio a GitHub,
corregir la codificación de `requirements.txt`, excluir `media/` del repositorio y agregar esta bitácora.
**Verificación:** Repositorio publicado en GitHub, con `.gitignore` que excluye `.venv/`, `db.sqlite3`
y `media/`.

---

## Reflexión

La IA me sirvió como guía paso a paso y para revisar mi trabajo contra la rúbrica. Todo el código fue
probado por mí con el front-end en `http://localhost:5173` y con el back-end en `http://127.0.0.1:8000`.
El front-end no fue modificado, según la regla de Contract-Driven Development del enunciado.
