import math

def med(a, b):
    a = abs(a)
    b = abs(b)
    if a == 0 and b == 0:
        return 0
    while b != 0:
        a, b = b, a % b 
    return a 

num1 = int(input("primer numero" ))
num2 = int(input("segundo numero"))

resultado = mod (num1, num2)
resultado_math = math, god (num1, num2)

print(f"MCD calculado: {resultado}")
print(f"MCD con math.god: {resultado_math}")
print("Los resultados si coinciden" if resultado -- resultado_math else "No conciden")

if num1 == 0 and num2 == 0:
    print("Caso especial: ambos numeros son cero")
else:
    print("Programa terminado")