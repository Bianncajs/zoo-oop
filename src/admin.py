class Administrador:
    def __init__(self, nome: str):
        self.nome = nome

    def relatorio_atividades(self, zoo) -> dict:
        rel = {}
        for t in zoo.tratadores.values():
            for act in t.atividades_realizadas:
                tarefa = act.get("tarefa", {})
                tipo = tarefa.get("tipo")
                if tipo in ("tratar", "alimentar", "banho_sol"):
                    rel.setdefault(t.nome, 0)
                    rel[t.nome] += 1
        return rel
