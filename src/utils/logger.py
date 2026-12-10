import logging
import time
from functools import wraps
from pathlib import Path


def configurar_logging():

    Path('logs').mkdir(exist_ok=True)

    logging.basicConfig(
        filename='logs/execucao.log',
        level=logging.INFO,
        format='[%(asctime)s] %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        encoding='utf-8',
        filemode='a'
    )
    
    
def registrar_execucao(funcao):

    @wraps(funcao)
    def wrapper(self, *args, **kwargs):

        inicio = time.perf_counter()

        status = 'ERRO'

        try:
            resultado = funcao(self, *args, **kwargs)
            status = 'OK'
            return resultado

        except Exception as e:
            status = f'ERRO ({e})'
            raise

        finally:
            duracao = time.perf_counter() - inicio

            mensagem = f'{self.nome}: {status} - {duracao:.3f}s'

            if status == 'OK':
                logging.info(mensagem)
            else:
                logging.error(mensagem)

    return wrapper