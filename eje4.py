#d. Escribir un programa que pida al usuario un número entero positivo y muestre por pantalla todos los números impares desde 1 hasta ese número separados por comas.

numero = int(input("Ingrese cualquier número: "))

if numero > 0:
    print("Ese numeró es mayor a cero")
    
    for n in range(1, 1 + numero):

        
        if n % 2 != 0:
            print(n, end=",")
            

elif numero < 0:
    print("Ese numeró es menor a cero")
    
    


