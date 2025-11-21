"""
Django settings for BACKEND_SGPC_FCVT project.
"""

import os
from pathlib import Path
from datetime import timedelta

# ======================================================
#  BASE Y RUTAS
# ======================================================
BASE_DIR = Path(__file__).resolve().parent.parent

UPLOAD_FOLDER = os.path.join(BASE_DIR, "banners")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ======================================================
#  CONFIGURACIÓN GENERAL
# ======================================================
SECRET_KEY = 'django-insecure-p7htx676tt29*ccfp#gsc7lq^0v68@9*6@lb7511yg$^$b-_z4'
DEBUG = True
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

# ======================================================
#  APLICACIONES INSTALADAS
# ======================================================
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Apps del proyecto
    'core',

    # Terceros
    'rest_framework',
    'rest_framework_simplejwt.token_blacklist',
    'corsheaders',
    'django_filters',
]

# ======================================================
#  MIDDLEWARE
# ======================================================
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'corsheaders.middleware.CorsMiddleware',  # 🔹 Debe ir arriba de CommonMiddleware
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# ======================================================
#  URLS Y WSGI
# ======================================================
ROOT_URLCONF = 'BACKEND_SGPC_FCVT.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'BACKEND_SGPC_FCVT.wsgi.application'

# ======================================================
#  BASE DE DATOS (PostgreSQL)
# ======================================================
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'SGPC_FCVT',
        'USER': 'postgres',
        'PASSWORD': '1234567',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

# ======================================================
#  VALIDACIÓN DE CONTRASEÑAS
# ======================================================
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# ======================================================
#  INTERNACIONALIZACIÓN
# ======================================================
LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'America/Guayaquil'
USE_I18N = True
USE_L10N = True
USE_TZ = True

# ======================================================
#  ARCHIVOS ESTÁTICOS Y MEDIA
# ======================================================
STATIC_URL = '/static/'
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ======================================================
#  REST FRAMEWORK
# ======================================================
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'core.authentication.CookieJWTAuthentication',  # ✅ JWT desde cookie
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
}

# ======================================================
#  SIMPLE JWT CONFIG
# ======================================================
SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(hours=2),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
}

# ======================================================
#  Usuario personalizado
# ======================================================
AUTH_USER_MODEL = "core.Usuario"

# ======================================================
#  CORS (para que Vue pueda enviar cookies al backend)
# ======================================================
CORS_ALLOW_CREDENTIALS = True
CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",  # frontend
    "http://127.0.0.1:5173",
]

CORS_ALLOW_HEADERS = [
    "content-type",
    "authorization",
    "x-csrftoken",
    "accept",
    "origin",
    "user-agent",
    "accept-encoding",
    "connection",
    "x-requested-with",
]

CORS_ALLOW_METHODS = ["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"]
