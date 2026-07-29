import random 

from alimentos import carboidratos, proteinas, frutas, graos

def sortear_carboidratos():
    return random.sample(carboidratos, 3)

def sortear_proteinas():
    return random.sample(proteinas, 2)

def sortear_frutas():
    return random.sample(frutas, 2)

def sortear_graos():
    return random.sample(graos, 2)