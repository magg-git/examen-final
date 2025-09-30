notas = []
opcion = 0
suma = 0
promedio = 0

while opcion != 5:
    print('''--MENÚ--
    1. Agregar nota
    2. Ver todas las notas
    3. Calcular el promedio
    4. Mostrar la nota más alta y la más baja
    5. Salir''')

    opcion = int(input("Ingrese una opción: "))

    match opcion:
        case 1:
            nota = float(input("Escriba la nota que desee ingresar: "))
            if nota < 0 or nota > 5:
                print("Nota inválida. Intente de nuevo.")
            else:
                notas.append(nota)
        case 2:
            print("las notas que tiene hasta el momento son: ", notas)
        case 3: 
            for nota in notas:
                suma += nota
            promedio = suma/len(notas)
            print("el promedio de las notas registradas es: ", promedio)
        case 4:
           print("La nota más alta es: ", max(notas))
           print("La nota más baja es: ", min(notas))
        case 5:
            break
        case _: 
            print("Opción inválida. Intente de nuevo.")

        

