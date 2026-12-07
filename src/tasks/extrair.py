from faker import Faker
import pandas as pd

fake = Faker('pt_BR')
Faker.seed(42)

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