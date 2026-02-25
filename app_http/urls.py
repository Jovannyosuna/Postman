from django.urls import path
from .views import gestion_tareas, detalle_tarea

# ¡OJO! Debe llamarse exactamente así:
urlpatterns = [
    path('tareas/', gestion_tareas),
    path('tareas/<int:tarea_id>/', detalle_tarea),
]