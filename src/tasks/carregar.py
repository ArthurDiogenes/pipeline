import pandas as pd
from task import Task
from utils.logger import registrar_execucao


def filtrar_vendas(df):
    
    df = df[df['status'] == 'Concluída']
    return df


def gerar_relatorio_mensal(df):

    relatorio = df.groupby(['ano', 'mes']).agg(
        faturamento=('valor_total', 'sum'),
        total_vendas=('id_venda', 'count'),
        unidades_vendidas=('quantidade', 'sum'),
        ticket_medio=('valor_total', 'mean'),
        clientes_unicos=('id_cliente', 'nunique')
    ).reset_index()

    return relatorio.round(2)


def gerar_relatorio_produtos(df):

    relatorio = df.groupby('produto').agg(
        faturamento=('valor_total', 'sum'),
        total_vendas=('id_venda', 'count'),
        unidades_vendidas=('quantidade', 'sum'),
        ticket_medio=('valor_total', 'mean')
    ).reset_index()

    relatorio = relatorio.sort_values(
        by='faturamento',
        ascending=False
    )

    return relatorio.round(2)


def validar_carga(df, relatorio_mensal, relatorio_produtos):

    if df.empty:
        raise ValueError('Nenhuma venda concluída encontrada.')

    original = round(df['valor_total'].sum(), 2)

    mensal = round(relatorio_mensal['faturamento'].sum(), 2)

    produtos = round(relatorio_produtos['faturamento'].sum(), 2)

    if not (original == mensal == produtos):
        raise ValueError('Inconsistência no faturamento.')

    if not (
        len(df)
        == relatorio_mensal['total_vendas'].sum()
        == relatorio_produtos['total_vendas'].sum()
    ):
        raise ValueError('Inconsistência na quantidade de vendas.')
    

def carregar():

    df = pd.read_csv('data/stage.csv')

    df = filtrar_vendas(df)

    relatorio_mensal = gerar_relatorio_mensal(df)
    relatorio_produtos = gerar_relatorio_produtos(df)
    
    validar_carga(df, relatorio_mensal, relatorio_produtos)

    relatorio_mensal.to_csv(
        'data/output.csv', index=False
    )

    relatorio_produtos.to_csv(
        'data/output_produtos.csv', index=False
    )

    print(f'Vendas concluídas: {len(df)}')

    print('\nRelatório mensal:')
    print(relatorio_mensal)

    print('\nRelatório de produtos:')
    print(relatorio_produtos)
    
class Carregar(Task):

    def __init__(self):
        super().__init__('Carregar')

    @registrar_execucao
    def executar(self):
        carregar()