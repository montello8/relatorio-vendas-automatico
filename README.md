# 📊 Relatório de Vendas Automático

Este projeto foi desenvolvido em **Python** para automatizar a análise de vendas.  
Ele lê planilhas em **Excel** ou **CSV**, calcula indicadores importantes e gera automaticamente:

✅ Total vendido  
✅ Produto mais vendido  
✅ Evolução mensal de vendas  
✅ Gráficos ilustrativos  
✅ Relatório em **PDF** e **Excel resumido**

---

## 🚀 Tecnologias Utilizadas
- [Python](https://www.python.org/)
- [Pandas](https://pandas.pydata.org/) → manipulação e análise de dados
- [Matplotlib](https://matplotlib.org/) / [Seaborn](https://seaborn.pydata.org/) → geração de gráficos
- [FPDF](https://pyfpdf.readthedocs.io/) → geração de PDF
- [XlsxWriter](https://xlsxwriter.readthedocs.io/) → exportação para Excel
- [OpenPyXL](https://openpyxl.readthedocs.io/) → leitura de arquivos Excel

---

## 📂 Estrutura do Projeto
RelatorioVendas/
├─ data/ → Coloque aqui os arquivos de vendas (.csv / .xlsx)
├─ reports/ → Relatórios gerados automaticamente (PDF/Excel/Gráficos)
├─ main.py → Script principal
├─ requirements.txt → Dependências do projeto
└─ README.md → Documentação

yaml
Copiar código

---

## ▶️ Como Executar

1. **Clone este repositório**:
   ```bash
   git clone https://github.com/SEU_USUARIO/relatorio-vendas-automatico.git
   cd relatorio-vendas-automatico
Crie e ative um ambiente virtual (opcional, mas recomendado):

bash
Copiar código
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
Instale as dependências:

bash
Copiar código
pip install -r requirements.txt
Adicione suas planilhas de vendas na pasta data/.

Execute o script principal:

bash
Copiar código
python main.py
📌 Os relatórios serão gerados automaticamente na pasta reports/.

📸 Exemplos de Saída
Relatório em PDF contendo indicadores + gráficos

Resumo em Excel com tabelas de vendas por produto e por mês

Gráficos gerados automaticamente:

Vendas por Produto	Vendas Mensais

(Os exemplos acima são gerados a partir de dados fictícios.)

🌟 Possíveis Melhorias Futuras
Interface gráfica simples (com Tkinter ou PyQt) para selecionar arquivos

Dashboard interativo em Streamlit ou Dash

Exportação em outros formatos (HTML, Power BI, etc.)

Agendamento automático para gerar relatórios diariamente/semana

📬 Contato
Se quiser trocar uma ideia ou dar sugestões, me chama aqui no GitHub ou pelo LinkedIn. 🚀
