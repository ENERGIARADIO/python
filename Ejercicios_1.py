

def ejercicio1():
    print("=== EJERCICIO 1: PROMEDIO DE 4 CALIFICACIONES ===")
    c1 = float(input("Ingresa la calificación 1: "))
    c2 = float(input("Ingresa la calificación 2: "))
    c3 = float(input("Ingresa la calificación 3: "))
    c4 = float(input("Ingresa la calificación 4: "))
    suma = c1 + c2 + c3 + c4
    promedio = suma / 4
    print(f"La suma de las calificaciones es: {suma}")
    print(f"El promedio es: {promedio}")

def ejercicio2():
    print("\n=== EJERCICIO 2: ÁREA DE UN RECTÁNGULO ===")
    base = float(input("Ingresa la base del rectángulo: "))
    altura = float(input("Ingresa la altura del rectángulo: "))
    area = base * altura
    print(f"El área del rectángulo es: {area}")

def ejercicio3():
    print("\n=== EJERCICIO 3: ÁREA DE TERRENO FORMA A ===")
    B = float(input("Ingresa la base (B): "))
    A = float(input("Ingresa la altura total (A): "))
    C = float(input("Ingresa la altura del rectángulo (C): "))
    altura_triangulo = A - C
    area_triangulo = (B * altura_triangulo) / 2
    area_rectangulo = B * C
    area_total = area_triangulo + area_rectangulo
    print(f"Área del triángulo: {area_triangulo}")
    print(f"Área del rectángulo: {area_rectangulo}")
    print(f"Área total del terreno: {area_total}")

def ejercicio_propuesto1():
    print("\n=== EJERCICIO PROPUESTO 1: ÁREA FIGURA ESPECIAL ===")
    import math
    R = float(input("Ingresa el radio (R): "))
    H = float(input("Ingresa la hipotenusa (H): "))
    cateto_faltante = math.sqrt(H**2 - R**2)
    area_triangulo = (R * cateto_faltante) / 2
    area_total_triangulos = area_triangulo * 2
    area_circulo = math.pi * R**2
    area_semicirculo = area_circulo / 2
    area_total = area_total_triangulos + area_semicirculo
    print(f"Altura del triángulo: {cateto_faltante}")
    print(f"Área de los dos triángulos: {area_total_triangulos}")
    print(f"Área del semicírculo: {area_semicirculo}")
    print(f"Área total de la figura: {area_total}")

def ejercicio_propuesto2():
    print("\n=== EJERCICIO PROPUESTO 2: CONVERSIÓN LITROS A GALONES ===")
    LITROS_POR_GALON = 3.785
    litros = float(input("Ingresa la producción de leche en litros: "))
    galones = litros / LITROS_POR_GALON
    precio_por_galon = float(input("Ingresa el precio por galón: $"))
    pago_total = galones * precio_por_galon
    print(f"Producción en galones: {galones:.2f}")
    print(f"Pago total: ${pago_total:.2f}")

def ejercicio_propuesto3():
    print("\n=== EJERCICIO PROPUESTO 3: DESCUENTO EN TRAJES ===")
    precio = float(input("Ingresa el precio del traje: $"))
    if precio > 2500:
        descuento = precio * 0.15
        precio_final = precio - descuento
        porcentaje = "15%"
    else:
        descuento = precio * 0.08
        precio_final = precio - descuento
        porcentaje = "8%"
    print(f"Precio original: ${precio:.2f}")
    print(f"Descuento aplicado: {porcentaje}")
    print(f"Valor del descuento: ${descuento:.2f}")
    print(f"Precio final: ${precio_final:.2f}")

def ejercicio_propuesto4():
    print("\n=== EJERCICIO PROPUESTO 4: PRESUPUESTO PARA BANQUETES ===")
    personas = int(input("Ingresa el número de personas: "))
    if personas > 300:
        costo_platillo = 75.00
    elif personas > 200:
        costo_platillo = 85.00
    else:
        costo_platillo = 95.00
    presupuesto = personas * costo_platillo
    print(f"Número de personas: {personas}")
    print(f"Costo por platillo: ${costo_platillo:.2f}")
    print(f"Presupuesto total: ${presupuesto:.2f}")

# Menú principal
while True:
    print("\n" + "="*50)
    print("MENÚ PRINCIPAL - EJERCICIOS DE ALGORITMIA")
    print("="*50)
    print("1. Promedio de 4 calificaciones")
    print("2. Área de un rectángulo")
    print("3. Área de terreno forma A")
    print("4. Área figura con triángulos y semicírculo")
    print("5. Conversión litros a galones")
    print("6. Descuento en trajes")
    print("7. Presupuesto para banquetes")
    print("8. Salir")
    
    opcion = input("Selecciona un ejercicio (1-8): ")
    
    if opcion == "1":
        ejercicio1()
    elif opcion == "2":
        ejercicio2()
    elif opcion == "3":
        ejercicio3()
    elif opcion == "4":
        ejercicio_propuesto1()
    elif opcion == "5":
        ejercicio_propuesto2()
    elif opcion == "6":
        ejercicio_propuesto3()
    elif opcion == "7":
        ejercicio_propuesto4()
    elif opcion == "8":
        print("¡Hasta luego!")
        break
    else:
        print("Opción no válida. Intenta de nuevo.")