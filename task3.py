from datetime import date

ano_atual = date.today().year
idade=(int(input("Qual sua idade? ")))
ano_de_nascimento = ano_atual-idade

print(ano_de_nascimento)
