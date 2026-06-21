diasA = input("Informe os dias para o projeto A:")
diasB = input("Informe os dias para o projeto B:")
diasC = input("Informe os dias para o projeto C:")
totalDias = int(diasA) + int(diasB) + int(diasC)
print("O total de dias para os projetos é:", totalDias)
if int(diasA) < 0 or int(diasB) < 0 or int(diasC) < 0:
    print("Erro - os dias não podem ser negativos.")