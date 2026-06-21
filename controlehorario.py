horario = int(input("Digite o horário (formato 24h): "))
if 8 <= horario <= 18:
    print("Acesso permitido!")
else:
    print("Acesso negado! Horário de acesso permitido: 8h às 18h.")