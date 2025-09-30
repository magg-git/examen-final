num = int(input("Ingrese un número: "))

suma = 0

for i in range(1, num + 1):
    if i % 2 == 0:
        print(-i, end=", ")
        suma += -i
    else:
        print(i, end=", ")
        suma += i
print()

print("La suma total de la serie es: ", suma)