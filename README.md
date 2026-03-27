# 📊 Pipeline de Dados Financeiros (End-to-End)

Projeto de engenharia de dados simulando uma pipeline completa (ETL) com ingestão, transformação e visualização de dados financeiros pessoais.

---

## 🚀 Objetivo

Desenvolver uma pipeline de dados **end-to-end** capaz de:

* Gerar ou ingerir dados financeiros
* Realizar tratamento e padronização
* Agregar informações para análise
* Disponibilizar dados para visualização em BI

---

## 🧱 Arquitetura da Solução

```bash
Ingestão (Python)
        ↓
Data Lake (CSV/Excel)
        ↓
Transformação (Pandas)
        ↓
Dados Tratados
        ↓
Dashboard (Power BI)
```

---

## 🛠️ Tecnologias Utilizadas

* Python
* Pandas
* Excel / CSV
* Power BI
* Git & GitHub

---

## 📂 Estrutura do Projeto

```bash
pipeline-dados/
│
├── data/
│   ├── raw/               # Dados brutos
│   └── processed/         # Dados tratados
│
├── scripts/
│   ├── ingestao.py        # Geração/ingestão de dados
│   ├── transformacao.py   # Limpeza e transformação
│   └── pipeline.py        # Orquestração do fluxo
│
├── README.md
└── requirements.txt
```

---

## 🔄 Etapas da Pipeline

### 1. Ingestão de Dados

* Geração de dados simulados financeiros
* Estrutura contendo data, categoria, valor e tipo (Receita/Despesa)

---

### 2. Transformação (ETL)

* Conversão de tipos (data e valor)
* Limpeza de dados nulos
* Padronização de datas
* Criação de coluna temporal (`data_mes`)
* Agregação por período e tipo de transação

---

### 3. Armazenamento

* Dados tratados salvos em formato CSV/Excel
* Estrutura pronta para consumo por ferramentas de BI

---

### 4. Visualização

Dashboard criado no Power BI contendo:

* 📊 Receita vs Despesa
* 💰 Saldo financeiro
* 📉 Taxa de economia
* 📈 Evolução mensal

---

## 📊 KPIs Desenvolvidos

* Receita Total
* Despesa Total
* Saldo
* Taxa de Economia (%)

---

## ▶️ Como Executar o Projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/pipeline-dados.git
cd pipeline-dados
```

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

### 3. Executar pipeline

```bash
python scripts/pipeline.py
```

---

## 📁 Saídas Geradas

* `data/raw/dados_brutos.*`
* `data/processed/dados_tratados.*`

---

## 📸 Dashboard

![Dashboard](assets/dashboardFIprint.png)

---

## 💡 Diferenciais do Projeto

* Pipeline de dados end-to-end
* Padronização de dados para BI
* Uso de boas práticas de ETL
* Estrutura inspirada em ambientes reais de dados
* Integração com ferramenta de visualização

---

## 🧠 Aprendizados

* Engenharia de dados (ETL)
* Manipulação de dados com Pandas
* Modelagem para análise
* Criação de métricas com DAX no Power BI
* Organização de projetos para portfólio

---

## 🚀 Possíveis Melhorias

* Integração com banco de dados (MySQL)
* Automação com agendadores (cron / Airflow)
* Deploy em nuvem
* Criação de API para consumo dos dados
* Evolução para aplicação SaaS financeira

---

## 👨‍💻 Autor

Steven Wendryll
📍 Espírito Santo - Brasil
🔗 LinkedIn: [https://www.linkedin.com/](https://www.linkedin.com/in/steven-wendryll/)
💻 GitHub: [https://github.com/](https://github.com/)

---

## ⭐ Contribuição

Sinta-se à vontade para abrir issues ou contribuir com melhorias!

---
