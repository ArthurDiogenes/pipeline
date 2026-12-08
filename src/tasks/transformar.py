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


def transformar():

    df_clientes = pd.read_csv('data/clientes.csv')
    df_vendas = pd.read_csv('data/vendas.csv')

    print(df_clientes.info())
    print(df_vendas.info())


if __name__ == '__main__':
    transformar()