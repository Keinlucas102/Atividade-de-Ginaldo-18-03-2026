nome = "Lucas Emmanuel Cassiano Luiz"
altura = 1.73
idade = 16

numeroA = int(input())
numeroB = int(input())

dias = int(input())
horas = int(input())
minutos = int(input())
segundos = int(input())


dia_s = dias * 86400
hora_s = horas * 3600
minuto_s = minutos * 60
soma_total = dia_s + hora_s + minuto_s + segundos
soma = numeroA + numeroB


print(f'Questão 1:  {soma}')
print(f'Questão 2: idade: {idade}, altura: {altura} e nome: {nome}')
print(f' A soma dos segundos é igual a: {soma_total}')



