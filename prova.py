def cadastrar_atleta():
    print("\n===== CADASTRAR ATLETA =====")

    altura_valida = True
    while altura_valida == True:
        try:
            altura = int(input("Digite a altura do jogador: "))
            if altura < 140 or altura > 230:
                print("Altura inválida. Altura deve ser entra 140 e 230 cm")
            else:
                altura_valida = False
        except ValueError:
                print("Digite apenas numeros e em centímetro!")

    print("Escolha a posição:")
    print("1 - Levantador")
    print("2 - Poteiro")
    print("3 - Central")
    print("4 - Líbero")


    tipo_posicao = True
    while tipo_posicao == True:
        try:
            posicao = int(input("Digite a posição: "))

            if posicao == 1:
                posicao = "Levantador"
                tipo_posicao = False
            elif posicao == 2:
                posicao = "Ponteiro"
                tipo_posicao = False
            elif posicao == 3:
                posicao = "Central"
                tipo_posicao = False
            elif posicao == 4:
                posicao = "Líbero"
                tipo_posicao = False
            else:
                print("Posição inválida! Tente novamente")
        except ValueError:
            print("Digite apenas os números informados")

    try:
        arquivo = open("atletas.txt", "a", encoding="utf-8")
        arquivo.write(str(altura) + ";" + posicao + "\n")
    except FileNotFoundError:
        pass
        arquivo.close()

    print("Jogador cadastrado com sucesso!")

def listar_avaliacoes():
    print("\n===== ATLETAS CADASTRADOS(AS) =====")

    try:
        arquivo = open("atletas.txt", "r", encoding="utf-8")
        linhas = arquivo.readlines()
        arquivo.close()

        if len(linhas) == 0:
            print("Não existem avaliações cadastradas.")
        else:
            numero = 1

            for linha in linhas:
                linha = linha.strip()

                if linha == "" or ";" not in linha:
                    continue

                dados = linha.split(";")

                altura = dados[0]
                posicao = dados[1]

                print("Atleta ", numero, "- Altura:", altura, "cm",
                      "- Posicão:", posicao)

                numero = numero + 1

    except FileNotFoundError:
        print("Ainda não existe nenhuma avaliação cadastrada.")

def consultar_estatisticas():
    print("\n===== ESTATÍSTICAS =====")

    try:
        arquivo = open("atletas.txt", "r", encoding="utf-8")
        linhas = arquivo.readlines()
        arquivo.close()

        if len(linhas) == 0:
            print("Não existem avaliações cadastradas.")
        else:
            total = 0
            levantador = 0
            ponteiro = 0
            central = 0
            libero = 0

            altura_mais_alto = 0
            posicao_mais_alto = ""

            altura_mais_baixo = 0
            posicao_mais_baixo = ""

            for linha in linhas:
                dados = linha.strip().split(";")

                altura = int(dados[0])
                posicao = dados[1]

                total = total + 1

                if posicao == "Levantador":
                    levantador = levantador + 1
                elif posicao == "Ponteiro":
                    ponteiro = ponteiro + 1
                elif posicao == "Central":
                    central = central + 1
                elif posicao == "Líbero":
                    libero = libero + 1

                if total == 1:
                    altura_mais_alto = altura
                    posicao_mais_alto = posicao

                    altura_mais_baixo = altura
                    posicao_mais_baixo = posicao

                else:
                    if altura > altura_mais_alto:
                        altura_mais_alto = altura
                        posicao_mais_alto = posicao

                    if altura < altura_mais_baixo:
                        altura_mais_baixo = altura
                        posicao_mais_baixo = posicao

            print("Total de atletas:", total)
            print("Levantador:", levantador)
            print("Ponteiro:", ponteiro)
            print("Central:", central)
            print("Líbero:", libero)

            print("\nAtleta mais alto:")
            print("Altura:", altura_mais_alto, "cm")
            print("Posição:", posicao_mais_alto)

            print("\nAtleta mais baixo: ")
            print("Altura:", altura_mais_baixo, "cm")
            print("Posição:", posicao_mais_baixo)

    except FileNotFoundError:
        print("Ainda não existe nenhuma avaliação cadastrada.")

while True:
    print("\n===== SISTEMA DE CADASTRO DE ATLETAS – VOLEI =====")
    print("1. Cadastrar atleta")
    print("2. Listar atleta")
    print("3. Consultar estatísticas")
    print("4. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_atleta()

    elif opcao == "2":
        listar_avaliacoes()

    elif opcao == "3":
        consultar_estatisticas()

    elif opcao == "4":
        print("Programa encerrado!")
        break

    else:
        print("Opção inválida! Tente novamente.")