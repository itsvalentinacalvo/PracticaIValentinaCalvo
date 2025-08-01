# Verificador de tipo de triángulo
print("=== VERIFICADOR DE TRIÁNGULOS ===")

# 1️⃣ Ingreso de datos
a = float(input("Ingrese el lado A del triángulo: "))
b = float(input("Ingrese el lado B del triángulo: "))
c = float(input("Ingrese el lado C del triángulo: "))

# 2️⃣ Verificar si los valores forman un triángulo válido
if (a + b > c) and (a + c > b) and (b + c > a):
    
    # 3️⃣ Identificar el tipo de triángulo
    if a == b == c:
        print("🔹 El triángulo es EQUILÁTERO")
    elif a == b or a == c or b == c:
        print("🔹 El triángulo es ISÓSCELES")
    else:
        print("🔹 El triángulo es ESCALENO")
else:
    print("⚠️ Los valores ingresados NO forman un triángulo válido.")
