from django.http import JsonResponse
from .models import Filme


def listar_filmes(request):
    filmes = Filme.objects.all()

    data = []

    for filme in filmes:
        data.append({
            "id": filme.id,
            "titulo": filme.titulo,
            "diretor": filme.diretor,
            "ano": filme.ano
        })

    return JsonResponse(data, safe=False)


def listar_lancamentos(request):
    filmes = Filme.objects.filter(classificacao='LANCAMENTO')

    data = []

    for filme in filmes:
        data.append({
            "id": filme.id,
            "titulo": filme.titulo,
            "diretor": filme.diretor,
            "ano": filme.ano,
            "classificacao": filme.classificacao
        })

    return JsonResponse(data, safe=False)


def buscar_filme_por_id(request, id):
    try:
        filme = Filme.objects.get(id=id)

        data = {
            "id": filme.id,
            "titulo": filme.titulo,
            "diretor": filme.diretor,
            "ano": filme.ano,
            "classificacao": filme.classificacao
        }

        return JsonResponse(data)

    except Filme.DoesNotExist:
        return JsonResponse(
            {"erro": "Filme não encontrado"},
            status=404
        )


def buscar_por_classificacao(request, classificacao):
    filmes = Filme.objects.filter(classificacao=classificacao)

    data = []

    for filme in filmes:
        data.append({
            "id": filme.id,
            "titulo": filme.titulo,
            "diretor": filme.diretor,
            "ano": filme.ano,
            "classificacao": filme.classificacao
        })

    return JsonResponse(data, safe=False)


def buscar_filmes(request, palavra):
    filmes = Filme.objects.filter(titulo__icontains=palavra)

    data = []

    for filme in filmes:
        data.append({
            "id": filme.id,
            "titulo": filme.titulo,
            "diretor": filme.diretor,
            "ano": filme.ano,
            "classificacao": filme.classificacao
        })

    return JsonResponse(data, safe=False)