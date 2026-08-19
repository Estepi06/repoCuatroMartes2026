import random

def registrar_usuario  (numero_usuarios):

    usuarios = []

    for _ in range(numero_usuarios):
    
        usuario = {

            "nombre":input("ingrese el nombre de usuario: "),
            "correo": input("ingrese su correo: "),
            "contraseña": input("Ingrese controseña")
        }
        usuarios.append(usuario)

    return usuarios

def registrar_medidas (numero_medidas):

    medidas = []

    for _ in range(numero_medidas):
        medida=random.randint(1,450)
        medidas.append(medida)
    return medidas


def promediar_medidas (medidas):

    promedio= sum(medidas)/len(medidas)
    return promedio


def clasificar_promedio(promedio):
    
