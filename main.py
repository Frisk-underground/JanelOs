import time

usuarios = {
    "miguel": "653456",
    "joao": "543221",
    "allana": "23432",
    "lasgota": "53245"
}

google = {
    "o que é inteligência artificial?": "IA é a simulação da inteligência humana por computadores.",
    "o que é machine learning?": "Machine Learning permite que máquinas aprendam com dados.",
    "o que é deep learning?": "Deep Learning usa redes neurais profundas.",
    "quem criou o python?": "Python foi criado por Guido van Rossum.",
    "o que é python?": "Python é uma linguagem de programação.",
    "o que é javascript?": "JavaScript é uma linguagem usada na web.",
    "quem criou o minecraft?": "Minecraft foi criado por Markus Persson.",
    "quem criou o windows?": "Windows foi criado pela Microsoft.",
    "o que é um sistema operacional?": "É o software que gerencia o computador.",
    "o que é programação?": "É o processo de criar programas.",
    "o que é um compilador?": "Converte código-fonte em código executável.",
    "o que é um algoritmo?": "Uma sequência de passos para resolver um problema.",
    "quem criou o linux?": "Linux foi criado por Linus Torvalds.",
    "o que é html?": "HTML é a linguagem de marcação da web.",
    "o que é css?": "CSS estiliza páginas web.",
    "o que é ram?": "RAM é a memória temporária do computador.",
    "o que é cpu?": "CPU é o processador do computador.",
    "quem criou a internet?": "A internet foi criada por diversos pesquisadores.",
    "o que é a mocha?": "MOCHA é uma linguagem de programação em desenvolvimento.",
    "o que é o janelos?": "JanelOS é um sistema operacional feito em Python."
}

def abrir_google():
    print("\n=== GOOGLE ===")
    pesquisa = input("Pesquise: ").lower()

    if pesquisa in google:
        print("\nResultado:")
        print(google[pesquisa])
    else:
        print("\nNenhum resultado encontrado.")

def abrir_chatgpt():
    print("\n=== CHATGPT ===")
    pergunta = input("Pergunte algo: ")

    if "oi" in pergunta.lower():
        print("Olá! Como posso ajudar?")
    elif "seu nome" in pergunta.lower():
        print("Meu nome é ChatGPT do JanelOS.")
    elif "janelos" in pergunta.lower():
        print("JanelOS é um sistema operacional criado em Python.")
    elif "mocha" in pergunta.lower():
        print("MOCHA é uma linguagem de programação em desenvolvimento.")
    else:
        print("Ainda estou aprendendo a responder essa pergunta.")

def sobre():
    print("""
==================================
           JanelOS
==================================

Versão: 0.1 Beta

Criador: Miguel

Sistema Operacional em Python

==================================
""")

def sistema():
    while True:

        print("""
========================
      JanelOS
========================

1 - Google
2 - ChatGPT
3 - Sobre
4 - Desligar

========================
""")

        opcao = input("Escolha: ")

        if opcao == "1":
            abrir_google()

        elif opcao == "2":
            abrir_chatgpt()

        elif opcao == "3":
            sobre()

        elif opcao == "4":
            print("Desligando sistema...")
            time.sleep(2)
            break

        else:
            print("Opção inválida.")

def login():

    print("""
==================================
      JanelOS 0.1 Beta
==================================
""")

    while True:

        usuario = input("Usuário: ")
        senha = input("Senha: ")

        if usuario in usuarios and usuarios[usuario] == senha:

            print("\nSistema iniciando...")
            time.sleep(3)

            print(f"\nBem-vindo, {usuario}!")

            sistema()
            break

        else:
            print("\nUsuário ou senha incorretos!")

login()