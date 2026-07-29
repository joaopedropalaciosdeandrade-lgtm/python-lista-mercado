from sorteio import (
    sortear_carboidratos,
    sortear_proteinas,
    sortear_frutas,
    sortear_graos
)

from memoria import salvar_lista, ler_lista, comparar_listas

from mensagem import montar_lista

from whatsapp import enviar_whatsapp

while True:

    # Faz os sorteios
    carboidratos = sortear_carboidratos()
    proteinas = sortear_proteinas()
    frutas = sortear_frutas()
    graos = sortear_graos()


    lista_semana = {
        "carboidratos": carboidratos,
        "proteinas": proteinas,
        "frutas": frutas,
        "graos": graos
    }


    try:
        lista_antiga = ler_lista()

        if comparar_listas(lista_semana, lista_antiga):
            print("Lista repetida. Sorteando novamente...")
            continue

        else:
            salvar_lista(lista_semana)
            break

    except FileNotFoundError:
        salvar_lista(lista_semana)
        break

salvar_lista(lista_semana)

texto = montar_lista(carboidratos, proteinas, frutas, graos)

print(texto)

enviar_whatsapp(texto)

lista_antiga = ler_lista()

import schedule
import time

def executar():
    # chama sua função principal
    enviar_whatsapp()

schedule.every().monday.at("09:00").do(executar)

while True:
    schedule.run_pending()
    time.sleep(30)