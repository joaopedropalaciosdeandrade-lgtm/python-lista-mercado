import json


def salvar_lista(lista):

    with open("dados/ultima_lista.json", "w", encoding="utf-8") as arquivo:
        json.dump(lista, arquivo, ensure_ascii=False, indent=4)


def ler_lista():

    with open("dados/ultima_lista.json", "r", encoding="utf-8") as arquivo:
        lista = json.load(arquivo)

    return lista


def comparar_listas(lista_nova, lista_antiga):

    if lista_nova == lista_antiga:
        return True
    else:
        return False