# calculadora.py
print("Bem-vindo à Calculadora em Python!")
 
numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

resultado = numero1 + numero2
print("O resultado é:", resultado)

resultado = numero1 - numero2
print("O resultado é:", resultado)

resultado = numero1 * numero2
print("O resultado é:", resultado)

if numero2 != 0:
    resultado = numero1 / numero2
    print("O resultado é:", resultado)
else:
    print("Não é possível dividir por zero!")
