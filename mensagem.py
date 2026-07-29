def montar_lista(carboidratos, proteinas, frutas, graos):

    mensagem = ""

    mensagem += "==============================\n"
    mensagem += "🛒 LISTA DE MERCADO DA SEMANA\n"
    mensagem += "==============================\n"

    mensagem += "\nCarboidratos\n"
    for item in carboidratos:
        mensagem += f"- {item}\n"

    mensagem += "\nProteínas\n"
    for item in proteinas:
        mensagem += f"- {item}\n"

    mensagem += "\nFrutas\n"
    for item in frutas:
        mensagem += f"- {item}\n"

    mensagem += "\nGrãos\n"
    for item in graos:
        mensagem += f"- {item}\n"

    return mensagem