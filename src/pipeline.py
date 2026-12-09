from task import Task


class Pipeline:

    def __init__(self):
        self.tarefas = []

    def adicionar_tarefa(self, tarefa: Task):
        self.tarefas.append(tarefa)

    def executar(self):

        for tarefa in self.tarefas:

            print(f'\nExecutando tarefa: {tarefa.nome}')

            tarefa.executar()

            print(f'Tarefa {tarefa.nome} finalizada com sucesso.')