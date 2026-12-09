
from random import randint, choice
from rich import print
from abc import ABC, abstractmethod


class Personagem(ABC):

    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida
        self.golpes = [
            "Soco",
            "Chute",
            "Espada",
            "Ataque especial"
        ]

    def atacar(self, alvo):
        dano = randint(10, 100)
        golpe = choice(self.golpes)

        print(f"\n[bold red]{self.nome}[/bold red] atacou com {golpe}!")
        print(f"Dano causado: {dano}")

        alvo.receber_dano(dano)

    def receber_dano(self, dano):
        self.vida -= dano

        if self.vida < 0:
            self.vida = 0

        print(f"[yellow]{self.nome} recebeu {dano} de dano![/yellow]")
        print(f"Vida restante: {self.vida}")

    @abstractmethod
    def curar(self):
        pass


class Guerreiro(Personagem):

    def curar(self):
        cura = randint(1, 100)
        self.vida += cura
        print(f"[green]{self.nome} recuperou {cura} de vida![/green]")


class Mago(Personagem):

    def curar(self):
        cura = randint(1, 100)
        self.vida += cura
        print(f"[cyan]{self.nome} usou magia e recuperou {cura} de vida![/cyan]")
