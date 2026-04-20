# Questionário de Geografia - Climas

def fazer_pergunta(pergunta, alternativas, resposta_correta):
    print("\n" + pergunta)
    for alt in alternativas:
        print(alt)
    
    resposta = input("Sua resposta: ").lower()
    
    if resposta == resposta_correta:
        print("✅ Correto!")
        return 1
    else:
        print(f"❌ Errado! Resposta correta: {resposta_correta}")
        return 0


pontuacao = 0

pontuacao += fazer_pergunta(
    "2. O clima tropical tem altas temperaturas e variação de chuvas. Qual correta?",
    ["a) Chuvas o ano todo", "b) Estação seca e chuvosa", "c) Clima frio", "d) Sem chuvas"],
    "b"
)

pontuacao += fazer_pergunta(
    "3. O clima semiárido ocorre em regiões com pouca água. Qual característica?",
    ["a) Muitas chuvas", "b) Frio intenso", "c) Pouca chuva e seca", "d) Neve constante"],
    "c"
)

pontuacao += fazer_pergunta
    print()# Questionário de Geografia - Climas
 
    fazer_pergunta(pergunta, alternativas, resposta_correta):
    print("\n" + pergunta)
    for alt in alternativas:
        print(alt)
    
    resposta = input("Sua resposta: ").lower()
    
    if resposta == resposta_correta:
        print("✅ Correto!")
        return 1
    else:
        print(f"❌ Errado! Resposta correta: {resposta_correta}")
        return 0


pontuacao = 0

pontuacao += fazer_pergunta(
    "2. O clima tropical tem altas temperaturas e variação de chuvas. Qual correta?",
    ["a) Chuvas o ano todo", "b) Estação seca e chuvosa", "c) Clima frio", "d) Sem chuvas"],
    "b"
)

pontuacao += fazer_pergunta(
    "3. O clima semiárido ocorre em regiões com pouca água. Qual característica?",
    ["a) Muitas chuvas", "b) Frio intenso", "c) Pouca chuva e seca", "d) Neve constante"],
    "c"
)
