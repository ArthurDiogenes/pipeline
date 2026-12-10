import pandas as pd
from task import Task
from utils.logger import registrar_execucao

def limpar_clientes(df):

    df['email'] = df['email'].fillna('Não informado')

    return df


def limpar_vendas(df):

    df = df.drop_duplicates()

    df = df.dropna(subset=['quantidade'])

    df['quantidade'] = df['quantidade'].astype(int)

    df['data_venda'] = pd.to_datetime(df['data_venda'])

    return df


def integrar_dados(df_clientes, df_vendas):

    df = pd.merge(
        df_vendas,
        df_clientes,
        on='id_cliente',
        how='inner'
    )

    return df


def enriquecer_dados(df):

    df['valor_total'] = (
        df['quantidade'] * df['preco_unitario']
    ).round(2)

    df['ano'] = df['data_venda'].dt.year
    df['mes'] = df['data_venda'].dt.month

    return df


def validar_transformacao(df):

    if df.empty:
        raise ValueError('DataFrame vazio após transformação.')

    if df.isna().any().any():
        raise ValueError('Existem valores nulos após transformação.')

    if df['id_venda'].duplicated().any():
        raise ValueError('Existem IDs de vendas duplicados.')

    if (df['quantidade'] <= 0).any():
        raise ValueError('Existem quantidades inválidas.')


def transformar():

    df_clientes = pd.read_csv('data/clientes.csv')
    df_vendas = pd.read_csv('data/vendas.csv')

    df_clientes = limpar_clientes(df_clientes)
    df_vendas = limpar_vendas(df_vendas)

    df = integrar_dados(df_clientes, df_vendas)
    df = enriquecer_dados(df)
    
    validar_transformacao(df)

    df.to_csv('data/stage.csv', index=False)

    print(f'Registros processados: {len(df)}')
    print(df.head())
    print(df.dtypes)
    
    #Validando correções
    print('\nValores nulos:')
    print(df.isna().sum())

    print('\nRegistros duplicados:')
    print(df.duplicated().sum())

    print('\nIDs de vendas duplicados:')
    print(df['id_venda'].duplicated().sum())


class Transformar(Task):

    def __init__(self):
        super().__init__('Transformar')

    @registrar_execucao
    def executar(self):
        transformar()