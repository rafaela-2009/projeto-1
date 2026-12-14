# função para converter celsius para fahrenheit(c)
def celsius_para_fahrenheit(c):
    fahrenheit = (c * 9/5) + 32
    return fahrenheit

# função para converter de km para milhas
def km_para_milhas(km):
    milhas = km * 0.621371
    return milhas

# função para converter quilograma para libras
def kg_para_libras(kg):
    libras = kg * 2.20462
    return libras

while True: 
    
    print("/n==== CONVERSOR DE UNIDADE ====")
    print(" 1 - Celsius para Fahrenheit  ")
    print(" 2 - Quilômetros para milhas ")
    print(" 3 - Quilogramas para libras ")
    print(" 0 - Sair ")
    
    opcao = input("Escolha uma opção")
    if opcao == "1":
        c = float(input("Digite a temperatura em Celsius: "))
        resultado = celsius_para_fahrenheit(c)
        print(f"Temperatura em Fahrenheit: {resultado:.2f} °F")


    elif opcao == "2":
        km = float(input("Digite a distância em quilômetros: "))
        resultado = km_para_milhas(km)
        print(f"Distância em milhas: {resultado:.2f}")


    elif opcao == "3":
        kg = float(input("Digite o peso em quilogramas: "))
        resultado = kg_para_libras(kg)
        print(f"Peso em libras: {resultado:.2f}")


    elif opcao == "0":
        print("O programa foi encerrado. Obrigada!")
        break


    else:
        print("A Opção escolhida esta inválida! Tente novamente.")