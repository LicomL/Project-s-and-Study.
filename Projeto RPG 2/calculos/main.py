from utils import criar_personagem
from combate import ataque_magico

print("🎲 CALCULADORA DE DANO - RPG DE MESA 🎲")

p1 = criar_personagem(1)
p2 = criar_personagem(2)

while p1.esta_vivo() and p2.esta_vivo():
    print("\n=== NOVA RODADA ===")

    dano_base = int(input("Dano base da skill: "))
    area = int(input("Área da skill (% do dano mágico): "))

    ataque_magico(p1, p2, dano_base, area)

    if not p2.esta_vivo():
        print(f"\n🏆 {p1.nome} venceu!")
        break

    ataque_magico(p2, p1, dano_base, area)

    if not p1.esta_vivo():
        print(f"\n🏆 {p2.nome} venceu!")
        break
