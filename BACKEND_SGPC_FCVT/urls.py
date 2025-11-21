from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('SGPC_FCVT/', include('core.urls')),  # 👈 Prefijo global aplicado aquí
]
