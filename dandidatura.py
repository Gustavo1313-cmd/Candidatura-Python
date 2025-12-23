print("Olá candidato! Vamos iniciar sua candidatura.")
print("A vaga é para segurança da empresa. Vamos checar os requisitos.")

nome = input("Digite aqui seu nome: ")
print("Seja muito bem vindo,", nome)

idade = int(input("Qual a sua idade? "))

if idade < 22:
    print(f"❌ {nome}, infelizmente sua idade ({idade}) está abaixo da mínima (22).")
    sys.exit()
else:
    print("Parabéns! Sua idade está apta para a vaga!") 

altura = float(input("Qual sua altura? (Use ponto, ex:1.75): "))

if altura < 1.75:
    print(f"❌ {nome}, sua altura ({altura}m) é insuficiente. Mínimo 1.75m.")
    sys.exit()
else:
    print("Parabéns, sua altura está aprovada para prosseguirmos.")

print("Agora, vamos falar da área financeira.")
print("Quais seus últimos 3 salários?")
salario1 = float(input("Salário 1: "))
salario2 = float(input("Salário 2: "))
salario3 = float(input("Salário 3: "))

meta = float(input("Qual a sua pretensão salarial na empresa? "))

media = (salario1 + salario2 + salario3) / 3

print(f"\n{nome}, sua média salarial anterior foi: R$ {media:.0f}")

if meta > 4000:
    print(f"❌ Infelizmente, sua pedida de R$ {meta:.0f} está fora do orçamento.")
else:
    print(f"🎉 PARABÉNS! Sua pedida de R$ {meta:.0f} foi aprovada!")
    print("Aguarde o contato do RH.")


