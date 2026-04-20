print(" Cálculo da Nota Qualitativa ")

# Entrada fixa (não repete)

total_aulas = int(input("Digite o total de aulas durante o mês: "))
total_atividades = int(input("Digite o total de atividades: "))

# Loop para repetir presenças e atividades
while True:
    nome = input("digite o nome do aluno ")
    presencas = int(input("\nDigite o número de presenças: "))
    comportamento = float(input("Digite a nota de comportamento (0 a 10): "))
    atividades_feitas = int(input("Digite quantas atividades foram feitas: "))

    # Cálculo da presença
    if total_aulas > 0:
        nota_presenca = (presencas / total_aulas) * 10
    else:
        nota_presenca = 0

    # Cálculo das atividades
    if total_atividades > 0:
        nota_atividades = (atividades_feitas / total_atividades) * 10
    else:
        nota_atividades = 0

    # Média final
    media = (comportamento + nota_presenca + nota_atividades) / 3

    # Resultado
    print("\n Resultado ")
    print("Nota qualitativa final de ",nome, "é :",round(media, 2))

    # Pergunta se quer repetir
    repetir = input("\nDeseja calcular novamente? (sim/nao): ").lower()

    if repetir != "sim":
        break