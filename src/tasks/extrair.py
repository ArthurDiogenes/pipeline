from faker import Faker
import pandas as pd
import random
from datetime import date
import numpy as np
from task import Task
from utils.logger import registrar_execucao

fake = Faker('pt_BR')

#Função para gerar clientes com imperfeições intencionais
def extrair_clientes(n=1000):
    clientes = []

    for i in range(1, n + 1):
        cliente = {
            'id_cliente': i,
            'nome': fake.name(),
            'email': fake.email(),
            'estado': fake.estado_sigla()
        }

        clientes.append(cliente)

    df_clientes = pd.DataFrame(clientes)

    indices = df_clientes.sample(frac=0.03).index
    df_clientes.loc[indices, 'email'] = None

    return df_clientes

#Função para gerar vendas
def extrair_vendas(df_clientes, n=10000):

    produtos = {
        'Mouse': 89.90,
        'Teclado': 159.90,
        'Monitor': 899.90,
        'Notebook': 3499.90,
        'Headset': 199.90,
        'Webcam': 249.90,
        'SSD': 349.90,
        'Memória RAM': 279.90,
        'Mousepad': 49.90,
        'Caixa de som': 129.90
    }

    ids_clientes = df_clientes['id_cliente'].tolist()

    vendas = []

    for i in range(1, n + 1):

        produto = random.choice(list(produtos.keys()))

        venda = {
            'id_venda': i,
            'id_cliente': random.choice(ids_clientes),
            'data_venda': fake.date_between(
                start_date=date(2026, 1, 1),
                end_date=date(2026, 11, 30)
            ),
            'produto': produto,
            'quantidade': random.randint(1, 5),
            'preco_unitario': produtos[produto],
            'status': random.choices(
                ['Concluída', 'Cancelada', 'Pendente'],
                weights=[85, 10, 5]
            )[0]
        }

        vendas.append(venda)

    df_vendas = pd.DataFrame(vendas)

    indices = df_vendas.sample(frac=0.005).index
    df_vendas.loc[indices, 'quantidade'] = None
    
    duplicatas = df_vendas.sample(frac=0.001)

    df_vendas = pd.concat(
    [df_vendas, duplicatas],
    ignore_index=True
)

    return df_vendas


def validar_extracao(df_clientes, df_vendas):

    total = len(df_clientes) + len(df_vendas)

    if total < 10000:
        raise ValueError('Quantidade insuficiente de registros.')

    if not df_vendas['id_cliente'].isin(df_clientes['id_cliente']).all():
        raise ValueError('Existem vendas com clientes inexistentes.')


#Função para extrair os dados geras e converte-los em .csv
def extrair():

    Faker.seed(42)
    random.seed(42)
    np.random.seed(42)

    df_clientes = extrair_clientes()
    df_vendas = extrair_vendas(df_clientes)
    
    validar_extracao(df_clientes, df_vendas)

    df_clientes.to_csv('data/clientes.csv', index=False)
    df_vendas.to_csv('data/vendas.csv', index=False)

    print(f'Clientes: {len(df_clientes)}')
    print(f'Vendas: {len(df_vendas)}')
    
    print('\nValores nulos em clientes:')
    print(df_clientes.isna().sum())

    print('\nValores nulos em vendas:')
    print(df_vendas.isna().sum())

    print('\nVendas duplicadas:')
    print(df_vendas.duplicated().sum())

    print('\nDistribuição dos status:')
    print(df_vendas['status'].value_counts())
    

# POO
class Extrair(Task):

    def __init__(self):
        super().__init__('Extrair')

    @registrar_execucao
    def executar(self):
        extrair()