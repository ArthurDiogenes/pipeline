import pandas as pd


def filtrar_vendas(df):
    
    df = df['status'] == ['Concluída']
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

