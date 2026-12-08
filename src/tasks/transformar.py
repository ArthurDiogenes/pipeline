import pandas as pd

def transformar():

    df_clientes = pd.read_csv('data/clientes.csv')
    df_vendas = pd.read_csv('data/vendas.csv')

    print(df_clientes.info())
    print(df_vendas.info())


if __name__ == '__main__':
    transformar()