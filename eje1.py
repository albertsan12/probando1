
palabra1 = input("Ingrese la prinmera palabra: ")
palabra2 = input("Ingrese la segunda palabra: ")

contador1 = 0
contador2 = 0

for i in palabra1:
    contador1 += 1
    
for i in palabra2:
    contador2 += 1


print(f"Hay {contador1} letras en la palabra1: {palabra1}")
print(f"Hay {contador2} letras en la palabra2: {palabra2}")