# BACKEND_SGPC_FCVT/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # prefijo SGPC_FCVT para todas las rutas de la app core
    path('SGPC_FCVT/', include('core.urls')),  
]
