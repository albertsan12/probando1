#Genere un archivo llamado repetir.py que solicite al usuario una palabra y una cantidad. Posteriormente debe mostrar por pantalla la palabra repetida la cantidad de veces escrita.

palabra = input("Ingrese una palabra: ")
cantidad = int(input("Ingrese la cantidad de veces: "))


for caracter in range(cantidad):
    print(f"{palabra}")
