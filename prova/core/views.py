from django.shortcuts import render
from core.templates import *

# Create your views here.
def inicial(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        avaliacao = request.POST.get('avaliacao')
        comentario = request.POST.get('comentario')

        contexto = {
            'nome': nome,
            'comentario': comentario,
            'avaliacao': avaliacao,
            'erro': None
        }

        return render(request, 'avaliacao.html', contexto )
    return render(request, 'inicial.html')