# BACKEND_SGPC_FCVT/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # prefijo SGPC_FCVT para todas las rutas de la app core
    path('SGPC_FCVT/', include('core.urls')),  
    
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


