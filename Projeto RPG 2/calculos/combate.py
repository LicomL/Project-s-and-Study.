import random

def ataque_magico(atacante, defensor, dano_base, area_skill_percent):
    print(f"\n{atacante.nome} ataca {defensor.nome}!")

    bonus_skill = atacante.dano_magico * (area_skill_percent / 100)
    dano_total = dano_base + bonus_skill

    # Redução mágica do alvo
    dano_total -= defensor.dano_magico
    if dano_total < 0:
        dano_total = 0

    # Verifica crítico
    critico = random.randint(1, 100)
    if critico <= atacante.chance_critico:
        dano_total *= atacante.dano_critico
        print("🔥 CRÍTICO!")

    dano_total = int(dano_total)
    defensor.hp -= dano_total

    print(f"Dano causado: {dano_total}")
    print(f"HP restante de {defensor.nome}: {defensor.hp}")
