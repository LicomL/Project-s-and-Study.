from personagem import Personagem

def criar_personagem(numero):
    print(f"\n=== Criar Personagem {numero} ===")
    return Personagem(
        nome=input("Nome: "),
        hp=int(input("HP: ")),
        mp=int(input("MP: ")),
        dano_fisico=int(input("Dano de Ataque Físico: ")),
        dano_magico=int(input("Dano de Ataque Mágico: ")),
        dano_critico=float(input("Multiplicador Crítico (ex: 2): ")),
        chance_critico=int(input("Chance Crítica (%): "))
    )
