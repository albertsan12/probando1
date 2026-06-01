#Escribir un programa que pida al usuario un número entero positivo y muestre por pantalla lacuenta atrás desde ese número hasta cero separados por comas

num = int(input("Ingrese un numeró: "))

for i in range(num, 0, -1):
    print(i)