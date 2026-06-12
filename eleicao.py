
# SISTEMA DE VOTAÇÃO


# Aqui estamos criando uma lista de candidatos.
# Cada número representa uma pessoa.
candidatos = {
    1: "Flavio",
    2: "Zema",
    3: "Caiado",
    4: "Lula"
}

# Aqui começamos a contar os votos.
# Todos começam com zero votos.
votos_candidatos = {
    1: 0,
    2: 0,
    3: 0,
    4: 0
}

# Estas variáveis vão guardar a quantidade
# de votos nulos, brancos e o total de votos.
votos_nulos = 0
votos_brancos = 0
total_votos = 0

# Mostra para o usuário quais números pode digitar.
print("=== ELEIÇÃO PRESIDENCIAL ===")
print("1 - Flavio")
print("2 - Zema")
print("3 - Caiado")
print("4 - Lula")
print("5 - Voto Nulo")
print("6 - Voto em Branco")
print("0 - Encerrar votação")

# Enquanto a votação não acabar,
# o programa continuará pedindo votos.
while True:

    # Pede ao usuário para digitar um código.
    voto = int(input("\nDigite o código do voto: "))

    # Se digitar 0, a votação termina.
    if voto == 0:
        break

    # Se o número for de um candidato,
    # soma um voto para ele.
    elif voto in candidatos:
        votos_candidatos[voto] += 1

        # Também aumenta o total de votos.
        total_votos += 1

        print("Voto registrado com sucesso!")

    # Se o usuário digitar 5,
    # conta como voto nulo.
    elif voto == 5:
        votos_nulos += 1
        total_votos += 1

        print("Voto nulo registrado!")

    # Se o usuário digitar 6,
    # conta como voto em branco.
    elif voto == 6:
        votos_brancos += 1
        total_votos += 1

        print("Voto em branco registrado!")

    # Se digitar qualquer outro número,
    # o programa avisa que está errado.
    else:
        print("Código inválido!")

# Agora vamos calcular as porcentagens.
# Primeiro verificamos se existe algum voto.
if total_votos > 0:

    # Regra de três para descobrir a porcentagem.
    percentual_nulos = (votos_nulos / total_votos) * 100

    percentual_brancos = (votos_brancos / total_votos) * 100

else:
    # Se ninguém votou, a porcentagem é zero.
    percentual_nulos = 0
    percentual_brancos = 0

# Mostra o resultado da eleição.
print("\n===== RESULTADO FINAL =====")

# Passa por todos os candidatos e mostra
# quantos votos cada um recebeu.
for codigo, nome in candidatos.items():
    print(f"{nome}: {votos_candidatos[codigo]} voto(s)")

# Mostra os votos nulos.
print(f"Votos nulos: {votos_nulos}")

# Mostra os votos em branco.
print(f"Votos em branco: {votos_brancos}")

# Mostra o total de votos registrados.
print(f"Total de votos: {total_votos}")

# Mostra a porcentagem de votos nulos.
print(f"Percentual de votos nulos: {percentual_nulos:.2f}%")

# Mostra a porcentagem de votos em branco.
print(f"Percentual de votos em branco: {percentual_brancos:.2f}%")