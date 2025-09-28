from dataclasses import dataclass, asdict
from typing import List, Dict

@dataclass
class Recinto:
    id: int
    nome: str
    animais_ids: List[int]
    limpo: bool = False

    def limpar(self) -> str:
        self.limpo = True
        return f"Recinto '{self.nome}' limpo."

    def to_dict(self) -> Dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict) -> "Recinto":
        return cls(data["id"], data["nome"], data.get("animais_ids", []), data.get("limpo", False))
