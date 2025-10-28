numero1 = (int(input("digite o 1º número: ")))
numero2 = (int(input("digite o 2º número: ")))
numero3 = (int(input("digite o 3º número: ")))

if numero1>numero2 and numero1>numero3:
    print(f"{numero1} que é o 1° número, é o maior número")
elif numero2>numero1 and numero2>numero3:
    print(f"{numero2} que é o 2° número, é o maior número")
else:
    print(f"{numero3} que é o 3° número, é o maior número")