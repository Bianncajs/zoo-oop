from src.repo import Zoo
from src.models import Animal

def test_adicionar_animal_tem_id():
    zoo = Zoo()
    a = Animal("Teste", "Especie", 1)
    zoo.adicionar_animal(a)
    assert a.id in zoo.animais
