# 📊 Relatório de Vendas Automático

Este projeto lê planilhas de vendas (Excel ou CSV), calcula indicadores importantes 
(total vendido, produto mais vendido, vendas mensais) e gera automaticamente gráficos, 
um relatório em **PDF** e um resumo em **Excel**.

## 🚀 Tecnologias
- Python
- Pandas
- Matplotlib / Seaborn
- FPDF
- XlsxWriter

## 📂 Estrutura

RelatorioVendas/
├─ data/ → Coloque aqui os arquivos de vendas (.csv / .xlsx)
├─ reports/ → Relatórios gerados automaticamente
└─ main.py → Script principal


## ▶️ Como rodar
1. Instale as dependências:
   ```bash
   pip install -r requirements.txt


2. Coloque seus arquivos de vendas na pasta data/

3. Execute:
    python main.py

Os relatórios serão gerados na pasta reports/

📸 Exemplo de Saída

relatorio_vendas.pdf com indicadores e gráficos

relatorio_vendas.xlsx com resumo



