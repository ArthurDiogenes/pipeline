from task import Task

class PipelineError(Exception):
    pass

class Pipeline:

    def __init__(self):
        self.tarefas = []

    def adicionar_tarefa(self, tarefa: Task):
        self.tarefas.append(tarefa)

    def executar(self):

        for tarefa in self.tarefas:

            print(f'\nExecutando tarefa: {tarefa.nome}')

            try:
                tarefa.executar()

            except Exception as e:
                raise PipelineError(
                    f'Erro na tarefa {tarefa.nome}: {e}'
                ) from e

            else:
                print(f'Tarefa {tarefa.nome} finalizada com sucesso.')