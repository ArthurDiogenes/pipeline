from faker import Faker
import pandas as pd
import random
from datetime import date

fake = Faker('pt_BR')
Faker.seed(42)
random.seed(42)

clientes = []

for i in range(1, 1001):
    cliente = {
        'id_cliente': i,
        'nome': fake.name(),
        'email': fake.email(),
        'estado': fake.estado_sigla()
    }

    clientes.append(cliente)

df_clientes = pd.DataFrame(clientes)

df_clientes.to_csv('data/clientes.csv', index=False)

print(df_clientes.head())
print(f'Total de clientes: {len(df_clientes)}')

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

vendas = []

for i in range(1, 10001):

    produto = random.choice(list(produtos.keys()))

    venda = {
        'id_venda': i,
        'id_cliente': random.choice(df_clientes['id_cliente'].tolist()),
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

df_vendas.to_csv('data/vendas.csv', index=False)


# Verificações
print(df_vendas.head())
print(f'Total de vendas: {len(df_vendas)}')

print('Clientes:', len(df_clientes))
print('Vendas:', len(df_vendas))
print('Total:', len(df_clientes) + len(df_vendas))

print(df_clientes.dtypes)
print(df_vendas.dtypes)

print(
    df_vendas['id_cliente'].isin(df_clientes['id_cliente']).all()
)

print(df_vendas['status'].value_counts())