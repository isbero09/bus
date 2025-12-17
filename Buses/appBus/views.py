from django.shortcuts import render

def formulario_vista(request):
    # La función render busca la ruta 'mi_app/formulario_simple.html'
    if request.method == 'POST':
        numero_bus = request.POST.get('numero_bus')
        color = request.POST.get('color')
        capacidad = request.POST.get('capacidad')
        return render(request, 'resultado.html', {
            'numero_bus': numero_bus,
            'color': color,
            'capacidad': capacidad
        })
    return render(request, 'appbus.html', {}) 