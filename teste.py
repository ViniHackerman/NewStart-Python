ano = int(input('Qual ano voce nasceu? '))
mes = int(input('Qual mes que voce nasceu?'))
dia = int(input('Qual dia que voce nasceu?'))
idade = 2025 - ano
lista_meses = ['nada','janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']
print('voce nasceu no mes ', lista_meses[mes])
if mes <= 8 and dia <= 6:
    print('Sua idade é', idade, 'anos')
else: print('sua idade é', idade - 1, 'anos')
    




