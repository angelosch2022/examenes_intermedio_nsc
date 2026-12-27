Aplicación web en Django para gestionar meseros, platos, comensales y pedidos.
Módulo II, Especialización en Python (UNMSM).

**Autor:** Nazario Angelo Silva Chiroque
}
# Sistema de restaurante (Django)

Gestión de pedidos, meseros y platos, con vistas web y API REST.

## Requisitos
- Python 3.10 o superior
- pip
- PostgreSQL instalado y en ejecución

## Instalación (Windows)

Desde la carpeta donde está `manage.py`:

Antes de migrar, crea la base de datos en PostgreSQL (pgAdmin o `psql`):

```sql
CREATE DATABASE bd_restaurant_app_nsc;
```

```powershell
python -m venv venv
venv\Scripts\activate
pip install django djangorestframework djangorestframework-simplejwt psycopg2-binary
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000/


Si el proyecto ya trae `requirements.txt`, usa `pip install -r requirements.txt`.

## Configuración (`settings.py`)
Ajustes que necesita el código de las vistas. Reemplaza `tu_app` por el nombre real de la app.

```python

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'tu_app',
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'bd_restaurant_app_nsc',
        'USER': 'postgres',
        'PASSWORD': 'tu_contraseña',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

# Autenticación con JWT
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
}

```

### Rutas del token (`urls.py`)

```python
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    # ...tus rutas
    path('api/token/', TokenObtainPairView.as_view()),
    path('api/token/refresh/', TokenRefreshView.as_view()),
]
```

## Funcionalidades

### Páginas generales
- **Inicio** (`index.html`).
- **Lista de platos** (`platos_list.html`): muestra platos de ejemplo escritos en la vista, no los de la base de datos.

### Pedidos
- **Estadísticas:** platos con precio mayor a 20 (del más caro al más barato), pedidos atendidos por meseros de nacionalidad peruana y su total.
- **Listado:** todos los pedidos, del más reciente al más antiguo.
- **Detalle:** información de un pedido.
- **Registro y edición:** campos fecha, comensal, mesero y plato, con estilo `form-control`. Al guardar, vuelve al listado.
- **Eliminación:** pide confirmación antes de borrar.

### Meseros
- **Listado:** solo meseros de nacionalidad peruana, con el total.
- **Detalle:** datos de un mesero.
- **Registro y edición:** usan el formulario `MeseroForm`.
- **Eliminación:** pide confirmación antes de borrar.

### Consultas JSON (sin autenticación)
- Meseros mayores de 25 años, ordenados por edad de menor a mayor.
- Platos con precio de 50 o más, del más caro al más barato.

### API REST (requiere autenticación)
Para probarla en Postman:

1. Envía `POST /api/token/` con `{"username": "tu_usuario", "password": "tu_contraseña"}` (el usuario de `createsuperuser`).
2. Copia el valor `access` de la respuesta.
3. En tus peticiones, elige **Authorization → Bearer Token** y pégalo.

Cuando venza, envía `POST /api/token/refresh/` con `{"refresh": "tu_token_refresh"}`.

| Operación | Método | Respuesta correcta | Errores |
|---|---|---|---|
| Listar meseros | GET | 200 | 401 sin token o vencido |
| Registrar mesero | POST | 201 | 400 datos inválidos |
| Ver un mesero | GET | 200 | 404 no existe |
| Actualizar (datos completos) | PUT | 202 | 400, 404 |
| Eliminar | DELETE | 204 (sin contenido) | 404 |

Las rutas exactas están en `urls.py`.