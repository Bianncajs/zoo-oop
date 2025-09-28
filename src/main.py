from src.repo import Zoo
from src.cli import menu_principal, seed_example

def main():
    zoo = Zoo()
    zoo.carregar()
    if not zoo.animais and not zoo.recintos and not zoo.tratadores:
        seed_example(zoo)
    try:
        menu_principal(zoo)
    finally:
        try:
            zoo.salvar()
            print("Dados salvos ao sair.")
        except Exception:
            print("Falha ao salvar automaticamente.")

if __name__ == "__main__":
    main()
