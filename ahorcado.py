#JUEGI DEL AHORCADO 
#UNIVERSIDAD INTERNACIONAL DEL ECUADOR 
#INGENIERIA EN CIBERSEGURIDAD
#MATEO ALVAREZ
#LOGICA DE PROGRAMACION
#TRABAJO AUTONOMO 2
#IMPORTACION DE RANDOM
import random
#DATOS INIICALES
palabras = ["ciberseguridad", "logica", "monica", "firewall", "repetitivo", "condicional", "variable", "estructura", "ganador", "programacion", "intento"]
#PREPARACION DEL JUEGO
palabra_secreta = random.choice(palabras)
palabra_escondida = ["_"]*len(palabra_secreta)
intentos = 6
letras_usadas = []
#OUTPUT DEL MENSAJE DE BIENVENIDA AL JUEGO
print("/"*60)
print("            BIENVENIDO AL JUEGO DEL AHORCADO")
print("/"*60)
print("la palabra tiene", len(palabra_secreta), "letras")
#CICLO REPETITIVO PRINCIPAL
while intentos > 0 and "_" in palabra_escondida:pass 