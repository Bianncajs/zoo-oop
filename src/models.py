from abc import ABC, abstractmethod
from typing import Dict

class ICuidados(ABC):
    @abstractmethod
    def alimentar(self) -> str:
        ...

    @abstractmethod
    def tratar(self) -> str:
        ...

class Animal(ICuidados):
    _id_counter = 1

    def __init__(self, nome: str, especie: str, idade: int):
        self.id = Animal._id_counter
        Animal._id_counter += 1
        self.nome = nome
        self.especie = especie
        self.idade = idade
        self.tratado = False
        self.alimentado = False
        self.limpo = False
        self.banho_sol = False

    def alimentar(self) -> str:
        self.alimentado = True
        return f"{self.nome} ({self.especie}) foi alimentado."

    def tratar(self) -> str:
        self.tratado = True
        return f"{self.nome} ({self.especie}) recebeu tratamento."

    def dar_banho_sol(self) -> str:
        self.banho_sol = True
        return f"{self.nome} ({self.especie}) tomou banho de sol."

    def limpar(self) -> str:
        self.limpo = True
        return f"Recinto de {self.nome} ({self.especie}) foi limpo."

    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "especie": self.especie,
            "idade": self.idade,
            "tratado": self.tratado,
            "alimentado": self.alimentado,
            "limpo": self.limpo,
            "banho_sol": self.banho_sol,
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "Animal":
        a = cls(data["nome"], data["especie"], data["idade"])
        a.id = data["id"]
        a.tratado = data.get("tratado", False)
        a.alimentado = data.get("alimentado", False)
        a.limpo = data.get("limpo", False)
        a.banho_sol = data.get("banho_sol", False)
        if a.id >= cls._id_counter:
            cls._id_counter = a.id + 1
        return a

class Leao(Animal):
    def alimentar(self) -> str:
        self.alimentado = True
        return f"{self.nome} (Leão) recebeu carne fresca."

    def tratar(self) -> str:
        self.tratado = True
        return f"{self.nome} (Leão) passou por exame veterinário específico para felídeos."

class Elefante(Animal):
    def alimentar(self) -> str:
        self.alimentado = True
        return f"{self.nome} (Elefante) recebeu vegetação e suplemento mineral."

    def tratar(self) -> str:
        self.tratado = True
        return f"{self.nome} (Elefante) recebeu tratamento de casco e verificação de dentes."

class Macaco(Animal):
    def alimentar(self) -> str:
        self.alimentado = True
        return f"{self.nome} (Macaco) recebeu frutas e petiscos enriquecidos."

    def tratar(self) -> str:
        self.tratado = True
        return f"{self.nome} (Macaco) foi avaliado quanto a comportamentos sociais."
