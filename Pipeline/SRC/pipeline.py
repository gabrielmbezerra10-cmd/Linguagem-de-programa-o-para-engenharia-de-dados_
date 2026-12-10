from task import Task


class Pipeline:

    def __init__(self):
        self.tarefas = []

    def adicionar_tarefa(self, tarefa: Task):

        if not isinstance(tarefa, Task):
            raise TypeError("A tarefa deve herdar de Task.")

        self.tarefas.append(tarefa)

    def executar(self):

        dados = None

        for tarefa in self.tarefas:

            print(f"\nExecutando tarefa: {tarefa.nome}")

            try:

                dados = tarefa.executar(dados)

                print(
                    f"Tarefa {tarefa.nome} "
                    "finalizada com sucesso."
                )

            except Exception as erro:

                print(
                    f"Erro na tarefa {tarefa.nome}: {erro}"
                )

                raise

        return dados