# Imports
import pathlib as pl
from pathlib import Path
from dados.base_herois import dados_herois


# (1) A opção de listar.
def listar_herois():

    print(" ===== LISTA DE HERÓIS =====")

    pasta = Path("imagems_herois")

    for arquivo in pasta.iterdir():
        print(arquivo.stem.title())
        print(" ")
    print(" ===== FINAL DA LISTA =====")
# (2) A opção de pesquisar.
def pesquisar_heroi():

    print("======= PESQUISAR HERÓI =======")

    nome = input("digite o nome do personagem:").strip().lower()

    for heroi in dados_herois:
        if heroi["nome"].lower() == nome:
            print("heroi encontrado!")
            print(f"Nome: {heroi['nome']}")
            print(f"Rota: {heroi['rotas']}")
            print(f"Tier: {heroi['tier']}")
            print(f"Resumo: {heroi['resumo']}")
            print(f"Estilo de jogo: {heroi['estilo_de_jogo']}")

            caminho_imagem = Path("imagems_herois") / heroi["imagem"]
            if caminho_imagem.exists():
                print(f"Imagem: {caminho_imagem} (OK)")
            else:
                print(f"Imagem não encontrada: {caminho_imagem}")

# (3) A opção de escolher por rota
def escolha_por_rota():

    print("======= ESCOLHA A ROTA =======")

    print("1 - Rota Superior (TOP)")
    print("2 - Rota Selva (JG)")
    print("3 - Rota do Meio (MID)")
    print("4 - Rota do Atirador (ADC)")
    print("5 - Rota do Suporte (SUP)")

    rota = input("digite o numero da rota que quer ver:").strip().lower()

    rota_alvo = ""

    if rota in ("1", "superior", "top"):
        rota_alvo = "Superior"
    elif rota in ("2", "selva", "jg"):
        rota_alvo = "Selva"
    elif rota in ("3", "meio", "mid"):
        rota_alvo = "Meio"
    elif rota in ("4", "ouro", "adc"):
        rota_alvo = "Atirador"
    elif rota in ("5", "apoio", "sup"):
        rota_alvo = "Suporte"
    else:
        print("Resposta INVALIDA!")
        return

    print(" ===== herois encontrados! =====")
    for heroi in dados_herois:
        if heroi["rotas"].lower() == rota_alvo.lower():
            print(f"Rota: {heroi['rotas']}")
            print(f"Nome: {heroi['nome']}")  
            print(" ")          
    print("Essa informação só corresponde a temporada 16 do Jogo.")

# (4) A opção de escolher ver Tier
def tier_do_heroi():

    print("======= LISTA DO HEROIS POR TIER =======")
    print("Os Tiers que existes é S, A, B, C.")
    print("Nem todos os tier vai ter porque so tem os tier S e A")
    print("Em versões pra frente vai ter todos os tiers")

    print("======= ESCOLHA A ROTA =======")
    
    print("1 - Tier rota Superior (TOP)")
    print("2 - Tier da Selva (JG)")
    print("3 - Tier do Meio (MID)")
    print("4 - Tier do Atirador (ADC)")
    print("5 - Tier do Suporte (SUP)")

    rota_tier = input("digite o numero da rota para ver o tier dela").strip().lower()

    rota_alvo = ""

    if rota_tier in ("1", "superior", "top"):
        rota_alvo = "Superior"
    elif rota_tier in ("2", "selva", "jg"):
        rota_alvo = "Selva"
    elif rota_tier in ("3", "meio", "mid"):
        rota_alvo = "Meio"
    elif rota_tier in ("4", "ouro", "adc"):
        rota_alvo = "Atirador"
    elif rota_tier in ("5", "apoio", "sup"):
        rota_alvo = "Suporte"
    else:
        print("Resposta INVALIDA!")
        return

    print(" ===== Tiers encontrados! =====")
    for heroi in dados_herois:
        if heroi["rotas"].lower() == rota_alvo.lower():
            print(f"tier: {heroi['tier']}")
            print(f"Nome: {heroi['nome']}")  
            print(" ")          
    print("Essa informação só corresponde a temporada 16 do Jogo.")

# Menu principal.
while True:
    print("========================================")
    print("CATALOGO DE HONOR OF KINGS")
    print("Bem-vindo!")
    print("Essas informações só corresponde a temporada 16 do Jogo.")
    print("========================================")

    print("1 - Listar todos os heróis")
    print("2 - Pesquisar herói")
    print("3 - Escolha por Rota")
    print("4 - Tier dos heróis")
    print("5 - Sair")

    opção = input("Escolha uma opção e digite o número: ").strip()

    if opção == "1":
        listar_herois()
    elif opção == "2":
        pesquisar_heroi()
    elif opção == "3":
        escolha_por_rota()
    elif opção == "4":
        tier_do_heroi()
    elif opção == "5":
        print("A sair...")
        break
    else:
        print("Resposta errada")
    