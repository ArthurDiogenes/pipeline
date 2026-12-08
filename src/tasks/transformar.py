import pandas as pd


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


def transformar():

    df_clientes = pd.read_csv('data/clientes.csv')
    df_vendas = pd.read_csv('data/vendas.csv')

    print(df_clientes.info())
    print(df_vendas.info())


if __name__ == '__main__':
    transformar()