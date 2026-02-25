from django.contrib import admin
from django.urls import path, include # No olvides importar 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('app_http.urls')), # Verifica que diga 'app_http.urls'
]