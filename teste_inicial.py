# 🎬 DASHBOARD YOUTUBE - TESTE INICIAL
# Criado por: Dener

import pandas as pd

print("=" * 50)
print("🚀 BEM-VINDO AO DASHBOARD YOUTUBE!")
print("👨‍💻 Desenvolvido por: Dener")
print("=" * 50)

# Criando uma mini tabela de canais
dados_canais = {
    'Canal': ['Canal A', 'Canal B', 'Canal C'],
    'Inscritos': [150000, 89000, 245000],
    'Views_Mes': [1200000, 750000, 2100000]
}

df = pd.DataFrame(dados_canais)
print("\n📊 Tabela de canais:")
print(df)

print("\n🎉 TUDO FUNCIONANDO PERFEITAMENTE!")

