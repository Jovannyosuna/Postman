from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Datos de prueba
tareas = [
    {"id": 1, "titulo": "Tarea Inicial", "completada": False}
]

@csrf_exempt
def gestion_tareas(request):  # <--- ESTE NOMBRE DEBE SER EXACTO
    if request.method == "GET":
        return JsonResponse(tareas, safe=False)
    
    if request.method == "POST":
        data = json.loads(request.body)
        nueva = {"id": len(tareas)+1, "titulo": data.get("titulo"), "completada": False}
        tareas.append(nueva)
        return JsonResponse(nueva, status=201)
    
    return JsonResponse({"error": "Metodo no permitido"}, status=405)

@csrf_exempt
def detalle_tarea(request, tarea_id): # <--- ESTE TAMBIÉN
    tarea = next((t for t in tareas if t["id"] == tarea_id), None)
    if not tarea:
        return JsonResponse({"error": "No encontrada"}, status=404)
    
    if request.method == "DELETE":
        tareas.remove(tarea)
        return JsonResponse({"mensaje": "Eliminada"})
        
    return JsonResponse(tarea)