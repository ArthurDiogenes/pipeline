from pathlib import Path
from pipeline import Pipeline
from tasks.extrair import Extrair
from tasks.transformar import Transformar
from tasks.carregar import Carregar
from utils.logger import configurar_logging


def main():

    Path('data').mkdir(exist_ok=True)

    configurar_logging()

    pipeline = Pipeline()

    pipeline.adicionar_tarefa(Extrair())
    pipeline.adicionar_tarefa(Transformar())
    pipeline.adicionar_tarefa(Carregar())

    pipeline.executar()


if __name__ == '__main__':
    main()