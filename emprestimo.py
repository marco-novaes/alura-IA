renda = float(input("Digite sua renda mensal: "))
parcela = float(input("Digite o valor da parcela do empréstimo: "))
if parcela > renda * 0.3:
    print("Empréstimo não aprovado. A parcela excede 30% da sua renda.")    
if renda < 2000:
    print("Empréstimo não aprovado. A renda mínima para solicitar um empréstimo é de R$1000,00.") 
else:
    print("Empréstimo aprovado. Parabéns!")   