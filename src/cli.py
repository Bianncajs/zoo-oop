from typing import Optional
from src.repo import Zoo
from src.models import Leao, Elefante, Macaco, Animal
from src.recinto import Recinto
from src.tratador import Tratador
from src.admin import Administrador

def imprimir_animais(zoo: Zoo) -> None:
    if not zoo.animais:
        print("Nenhum animal cadastrado.")
        return
    print("Animais no zoológico:")
    for a in zoo.animais.values():
        print(f"ID: {a.id} | Nome: {a.nome} | Espécie: {a.especie} | Idade: {a.idade} | Alimentado: {a.alimentado} | Tratado: {a.tratado}")

def imprimir_tratadores(zoo: Zoo) -> None:
    if not zoo.tratadores:
        print("Nenhum tratador cadastrado.")
        return
    print("Tratadores:")
    for t in zoo.tratadores.values():
        print(f"ID: {t.id} | Nome: {t.nome} | Tarefas agendadas: {len(t.cronograma)} | Atividades realizadas: {len(t.atividades_realizadas)}")

def imprimir_recintos(zoo: Zoo) -> None:
    if not zoo.recintos:
        print("Nenhum recinto cadastrado.")
        return
    print("Recintos:")
    for r in zoo.recintos.values():
        print(f"ID: {r.id} | Nome: {r.nome} | Animais: {r.animais_ids} | Limpo: {r.limpo}")

def solicitar_int(text: str) -> int:
    v = input(text)
    try:
        return int(v)
    except ValueError:
        raise ValueError("Entrada inválida — era esperado um número inteiro.")

def seed_example(zoo: Zoo):
    r1 = Recinto(1, "Savanna", [])
    r2 = Recinto(2, "Jungle", [])
    zoo.adicionar_recinto(r1)
    zoo.adicionar_recinto(r2)
    a1 = Leao("Simba", "Leao", 5)
    a2 = Elefante("Dumbo", "Elefante", 10)
    a3 = Macaco("George", "Macaco", 3)
    zoo.adicionar_animal(a1, 1)
    zoo.adicionar_animal(a2, 1)
    zoo.adicionar_animal(a3, 2)
    t1 = Tratador("Carlos")
    t2 = Tratador("Mariana")
    zoo.adicionar_tratador(t1)
    zoo.adicionar_tratador(t2)
    t1.agendar_tarefa({"tipo": "alimentar", "animal_id": a1.id})
    t1.agendar_tarefa({"tipo": "tratar", "animal_id": a2.id})
    t2.agendar_tarefa({"tipo": "banho_sol", "animal_id": a3.id})
    t2.agendar_tarefa({"tipo": "limpar_recinto", "recinto_id": 2})

def menu_principal(zoo: Zoo):
    admin = Administrador("Admin")
    while True:
        print("\n--- Menu Principal ---")
        print("1. Cadastrar animal")
        print("2. Cadastrar recinto")
        print("3. Cadastrar tratador")
        print("4. Agendar tarefa para tratador")
        print("5. Executar próxima tarefa de um tratador")
        print("6. Exibir relatórios do administrador")
        print("7. Listar dados")
        print("8. Salvar dados")
        print("9. Carregar dados")
        print("0. Sair")
        escolha = input("Escolha: ")
        try:
            if escolha == "1":
                nome = input("Nome do animal: ")
                especie = input("Espécie: ")
                idade = solicitar_int("Idade: ")
                especie_lower = especie.lower()
                if especie_lower in ("leao", "leão"):
                    a = Leao(nome, especie, idade)
                elif especie_lower == "elefante":
                    a = Elefante(nome, especie, idade)
                elif especie_lower == "macaco":
                    a = Macaco(nome, especie, idade)
                else:
                    a = Animal(nome, especie, idade)
                imprimir_recintos(zoo)
                try:
                    recinto_id = int(input("ID do recinto para alocar (enter para pular): ") or 0)
                except ValueError:
                    recinto_id = 0
                zoo.adicionar_animal(a, recinto_id if recinto_id else None)
                print(f"Animal '{a.nome}' cadastrado com id {a.id}.")

            elif escolha == "2":
                rid = len(zoo.recintos) + 1
                rnome = input("Nome do recinto: ")
                r = Recinto(rid, rnome, [])
                zoo.adicionar_recinto(r)
                print(f"Recinto '{r.nome}' cadastrado com id {r.id}.")

            elif escolha == "3":
                tnome = input("Nome do tratador: ")
                t = Tratador(tnome)
                zoo.adicionar_tratador(t)
                print(f"Tratador '{t.nome}' cadastrado com id {t.id}.")

            elif escolha == "4":
                imprimir_tratadores(zoo)
                tid = solicitar_int("ID do tratador que receberá a tarefa: ")
                t = zoo.get_tratador(tid)
                imprimir_animais(zoo)
                imprimir_recintos(zoo)
                tipo = input("Tipo de tarefa (alimentar/tratar/banho_sol/limpar_recinto): ")
                if tipo in ("alimentar", "tratar", "banho_sol"):
                    aid = solicitar_int("ID do animal: ")
                    tarefa = {"tipo": tipo, "animal_id": aid}
                elif tipo == "limpar_recinto":
                    rid = solicitar_int("ID do recinto: ")
                    tarefa = {"tipo": tipo, "recinto_id": rid}
                else:
                    print("Tipo inválido.")
                    continue
                t.agendar_tarefa(tarefa)
                print("Tarefa agendada com sucesso.")

            elif escolha == "5":
                imprimir_tratadores(zoo)
                tid = solicitar_int("ID do tratador que executará a próxima tarefa: ")
                t = zoo.get_tratador(tid)
                resultado = t.executar_proxima(zoo)
                if resultado:
                    print("Resultado:", resultado)
                else:
                    print("Nenhuma tarefa na fila desse tratador.")

            elif escolha == "6":
                rel = admin.relatorio_atividades(zoo)
                if not rel:
                    print("Nenhuma atividade registrada ainda.")
                else:
                    print("Relatório de atividades por tratador:")
                    for nome, qtd in rel.items():
                        print(f"- {nome}: {qtd} atividades (alimentar/tratar/banho_sol)")

            elif escolha == "7":
                imprimir_animais(zoo)
                imprimir_recintos(zoo)
                imprimir_tratadores(zoo)

            elif escolha == "8":
                zoo.salvar()
                print("Dados salvos com sucesso.")

            elif escolha == "9":
                zoo.carregar()
                print("Dados carregados (se o arquivo existia).")

            elif escolha == "0":
                print("Saindo...")
                break

            else:
                print("Opção inválida.")

        except Exception as e:
            print("Erro:", e)
