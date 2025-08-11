import random
import string

def generar_contraseña(longitud=12):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    contraseña = ''.join(random.choice(caracteres) for i in range(longitud))
    return contraseña

print("🔒 Generador de Contraseñas Seguras 🔒")
longitud = int(input("Ingrese la longitud de la contraseña: "))
print("Contraseña generada:", generar_contraseña(longitud))
