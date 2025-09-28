from collections import deque
from typing import List, Dict, Optional

class Tratador:
    _id_counter = 1

    def __init__(self, nome: str):
        self.id = Tratador._id_counter
        Tratador._id_counter += 1
        self.nome = nome
        self.cronograma = deque()  # fila de tarefas (dict)
        self.atividades_realizadas: List[Dict] = []

    def agendar_tarefa(self, tarefa: Dict):
        self.cronograma.append(tarefa)

    def executar_proxima(self, zoo) -> Optional[str]:
        if not self.cronograma:
            return None
        tarefa = self.cronograma.popleft()
        tipo = tarefa.get("tipo")
        animal_id = tarefa.get("animal_id")
        recinto_id = tarefa.get("recinto_id")
        resultado = ""
        try:
            if tipo == "alimentar":
                animal = zoo.get_animal(animal_id)
                resultado = animal.alimentar()
            elif tipo == "tratar":
                animal = zoo.get_animal(animal_id)
                resultado = animal.tratar()
            elif tipo == "banho_sol":
                animal = zoo.get_animal(animal_id)
                resultado = animal.dar_banho_sol()
            elif tipo == "limpar_recinto":
                recinto = zoo.get_recinto(recinto_id)
                resultado = recinto.limpar()
            else:
                resultado = f"Tarefa desconhecida: {tipo}"
        except Exception as e:
            resultado = f"Erro ao executar tarefa: {e}"

        self.atividades_realizadas.append({
            "tarefa": tarefa,
            "resultado": resultado,
        })
        return resultado

    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "cronograma": list(self.cronograma),
            "atividades_realizadas": self.atividades_realizadas,
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "Tratador":
        t = cls(data["nome"])
        t.id = data["id"]
        t.cronograma = deque(data.get("cronograma", []))
        t.atividades_realizadas = data.get("atividades_realizadas", [])
        if t.id >= cls._id_counter:
            cls._id_counter = t.id + 1
        return t