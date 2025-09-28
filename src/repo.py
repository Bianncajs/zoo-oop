import json
import os
from typing import Dict, Optional
from src.models import Animal, Leao, Elefante, Macaco
from src.recinto import Recinto
from src.tratador import Tratador

DATA_FILE = "zoo_data.json"

class Zoo:
    def __init__(self):
        self.animais: Dict[int, Animal] = {}
        self.recintos: Dict[int, Recinto] = {}
        self.tratadores: Dict[int, Tratador] = {}

    def adicionar_animal(self, animal: Animal, recinto_id: Optional[int] = None) -> None:
        self.animais[animal.id] = animal
        if recinto_id:
            recinto = self.get_recinto(recinto_id)
            recinto.animais_ids.append(animal.id)

    def get_animal(self, animal_id: int) -> Animal:
        animal = self.animais.get(animal_id)
        if not animal:
            raise ValueError(f"Animal com id {animal_id} não encontrado")
        return animal

    def adicionar_recinto(self, recinto: Recinto) -> None:
        self.recintos[recinto.id] = recinto

    def get_recinto(self, recinto_id: int) -> Recinto:
        recinto = self.recintos.get(recinto_id)
        if not recinto:
            raise ValueError(f"Recinto com id {recinto_id} não encontrado")
        return recinto

    def adicionar_tratador(self, tratador: Tratador) -> None:
        self.tratadores[tratador.id] = tratador

    def get_tratador(self, tratador_id: int) -> Tratador:
        t = self.tratadores.get(tratador_id)
        if not t:
            raise ValueError(f"Tratador com id {tratador_id} não encontrado")
        return t

    def salvar(self, filename: str = DATA_FILE) -> None:
        data = {
            "animais": [a.to_dict() for a in self.animais.values()],
            "recintos": [r.to_dict() for r in self.recintos.values()],
            "tratadores": [t.to_dict() for t in self.tratadores.values()],
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def carregar(self, filename: str = DATA_FILE) -> None:
        if not os.path.exists(filename):
            return
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.animais = {}
        for a in data.get("animais", []):
            especie = a.get("especie", "")
            if especie.lower() in ("leao", "leão"):
                obj = Leao.from_dict(a)
            elif especie.lower() == "elefante":
                obj = Elefante.from_dict(a)
            elif especie.lower() == "macaco":
                obj = Macaco.from_dict(a)
            else:
                obj = Animal.from_dict(a)
            self.animais[obj.id] = obj

        self.recintos = {r["id"]: Recinto.from_dict(r) for r in data.get("recintos", [])}
        self.tratadores = {t["id"]: Tratador.from_dict(t) for t in data.get("tratadores", [])}
