import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns
from fpdf import FPDF


data_folder = "data"
files = [f for f in os.listdir(data_folder) if f.endswith(('.csv', '.xlsx'))]

df_list = []
for file in files:
    path = os.path.join(data_folder, file)
    if file.endswith('.csv'):
        df_list.append(pd.read_csv(path))
    else:
        df_list.append(pd.read_excel(path))

df = pd.concat(df_list, ignore_index=True)

df['Data'] = pd.to_datetime(df['Data'])
total_vendido = df['Valor'].sum()
produto_mais_vendido = df.groupby('Produto')['Quantidade'].sum().idxmax()
vendas_produto = df.groupby('Produto')['Valor'].sum().sort_values(ascending=False)
vendas_mensal = df.groupby(df['Data'].dt.to_period('M'))['Valor'].sum()

os.makedirs("reports", exist_ok=True)

plt.figure(figsize=(8,5))
sns.barplot(x=vendas_produto.index, y=vendas_produto.values)
plt.title("Vendas por Produto")
plt.ylabel("Valor Vendido")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/vendas_produto.png")
plt.close()

plt.figure(figsize=(8,5))
vendas_mensal.plot(kind='line', marker='o')
plt.title("Vendas Mensais")
plt.ylabel("Valor Vendido")
plt.tight_layout()
plt.savefig("reports/vendas_mensal.png")
plt.close()

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", "B", 16)
pdf.cell(0, 10, "Relatório de Vendas", ln=True, align="C")
pdf.set_font("Arial", "", 12)
pdf.ln(10)
pdf.cell(0, 10, f"Total Vendido: R$ {total_vendido:,.2f}", ln=True)
pdf.cell(0, 10, f"Produto Mais Vendido: {produto_mais_vendido}", ln=True)
pdf.image("reports/vendas_produto.png", x=10, y=None, w=180)
pdf.ln(85)
pdf.image("reports/vendas_mensal.png", x=10, y=None, w=180)
pdf.output("reports/relatorio_vendas.pdf")

# 5️⃣ Gerar Excel resumido
with pd.ExcelWriter("reports/relatorio_vendas.xlsx", engine='xlsxwriter') as writer:
    vendas_produto.to_excel(writer, sheet_name="Vendas por Produto")
    vendas_mensal.to_excel(writer, sheet_name="Vendas Mensais")

print("Relatório gerado com sucesso!")
