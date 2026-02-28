class Personagem:
    def __init__(self, nome, hp, mp, dano_fisico, dano_magico,
                 dano_critico, chance_critico):
        self.nome = nome
        self.hp = hp
        self.mp = mp
        self.dano_fisico = dano_fisico
        self.dano_magico = dano_magico
        self.dano_critico = dano_critico
        self.chance_critico = chance_critico

    def esta_vivo(self):
        return self.hp > 0
