
# 1️ Variables y Tipos de Datos
print("=== 1. Variables y Tipos de Datos ===")
entero = 10
flotante = 3.14
cadena = "Hola Python"
booleano = True

print(f"Entero: {entero}, Flotante: {flotante}, Cadena: {cadena}, Booleano: {booleano}\n")

# 2️ Operadores Aritméticos
print("=== 2. Operadores Aritméticos ===")
a = 15
b = 4
print(f"Suma: {a + b}")
print(f"Resta: {a - b}")
print(f"Multiplicación: {a * b}")
print(f"División: {a / b}")
print(f"Módulo: {a % b}\n")

# 3️ Operadores Lógicos y Condicionales
print("=== 3. Operadores Lógicos y Condicionales ===")
edad = int(input("Ingrese su edad: "))
if edad >= 18 and edad < 60:
    print("Eres un adulto.")
elif edad >= 60:
    print("Eres un adulto mayor.")
else:
    print("Eres menor de edad.")
print()

# 4️ Funciones y Recursividad
print("=== 4. Funciones y Recursividad ===")

def factorial(n):
    """Calcula el factorial de un número usando recursividad"""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

num = int(input("Ingrese un número para calcular su factorial: "))
print(f"El factorial de {num} es: {factorial(num)}\n")

# 5️ Loops: For
print("=== 5. Bucle For ===")
for i in range(1, 6):
    print(f"Iteración número {i}")
print()

# 6️ Loops: While
print("=== 6. Bucle While ===")
contador = 1
while contador <= 5:
    print(f"Contador: {contador}")
    contador += 1
print()

# 7️ Listas y Manipulación
print("=== 7. Listas y Manipulación ===")
frutas = ["manzana", "pera", "naranja"]
print(f"Lista original: {frutas}")
frutas.append("plátano")
print(f"Lista después de agregar: {frutas}")
frutas.remove("pera")
print(f"Lista después de eliminar 'pera': {frutas}\n")

# 8️ Promedio de una lista
print("=== 8. Promedio de una lista ===")
numeros = input("Ingrese números separados por comas: ")
lista_numeros = [float(x) for x in numeros.split(",")]
promedio = sum(lista_numeros) / len(lista_numeros)
print(f"El promedio es: {promedio}\n")

# 9️ Palíndromo
print("=== 9. Palíndromo ===")
palabra = input("Ingrese una palabra: ").lower()
if palabra == palabra[::-1]:
    print("Es un palíndromo.\n")
else:
    print("No es un palíndromo.\n")

# 10 Contador de vocales
print("=== 10. Contador de vocales ===")
texto = input("Ingrese una cadena: ").lower()
vocales = "aeiou"
contador = sum(1 for letra in texto if letra in vocales)
print(f"La cadena tiene {contador} vocales.\n")

# 11️ Conversor de temperatura
print("=== 11. Conversor de temperatura ===")
opcion = input("¿Convertir de (C)elsius a Fahrenheit o de (F)ahrenheit a Celsius? ").lower()
temp = float(input("Ingrese la temperatura: "))
if opcion == "c":
    resultado = (temp * 9/5) + 32
    print(f"{temp}°C = {resultado}°F\n")
elif opcion == "f":
    resultado = (temp - 32) * 5/9
    print(f"{temp}°F = {resultado}°C\n")
else:
    print("Opción no válida.\n")

# 12️ Adivina el número
print("=== 12. Adivina el número ===")
import random
numero_secreto = random.randint(1, 100)
intento = None

while intento != numero_secreto:
    intento = int(input("Adivina el número (1-100): "))
    if intento < numero_secreto:
        print("Demasiado bajo.")
    elif intento > numero_secreto:
        print("Demasiado alto.")
    else:
        print("🎉 ¡Correcto! Has adivinado el número.\n")

# 13️ Generador de contraseñas
print("=== 13. Generador de contraseñas ===")
import string
longitud = int(input("Ingrese la longitud de la contraseña: "))
caracteres = string.ascii_letters + string.digits + string.punctuation
password = "".join(random.choice(caracteres) for _ in range(longitud))
print(f"Tu contraseña generada es: {password}")