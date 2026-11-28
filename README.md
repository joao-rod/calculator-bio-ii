# Calculadora de Predição de Massa Corporal — Regressão Linear Múltipla

[![SPSS](https://img.shields.io/badge/SPSS-054ADA?style=for-the-badge&logo=ibm&logoColor=white)](https://www.ibm.com/products/spss-statistics)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)

Aplicação interativa desenvolvida como parte do seminário da disciplina de **Bioestatística II**, com o objetivo de demonstrar a aplicação de um modelo de **Regressão Linear Múltipla** na estimativa da massa corporal (kg), utilizando variáveis antropométricas, clínicas, bioquímicas e comportamentais.

---

## Resumo do Projeto

O estudo utilizou uma base de dados inicialmente composta por **462 indivíduos** (`data/massa_corp.sav`), submetida a análises no **IBM SPSS**, incluindo seleção de variáveis, avaliação dos pressupostos da regressão linear e diagnóstico de observações influentes.

Após os procedimentos de análise e a exclusão de casos influentes, o modelo final foi ajustado com **457 observações**, apresentando os seguintes resultados:

- **R² ajustado:** 0,738;
- **Estatística F:** 257,277;
- **Erro padrão da estimativa:** 9,90 kg.

### Variáveis preditoras

O modelo final foi composto por cinco variáveis:

- **Estatura** (cm);
- **Perímetro da cintura** (cm);
- **Colesterol total** (mg/dL);
- **Nível de atividade física** (classificação IPAQ);
- **Pressão Arterial Sistólica — PAS** (mmHg).

## Funcionalidades da Aplicação

- **Estimativa da massa corporal:** permite informar os valores das variáveis preditoras e obter uma estimativa baseada no modelo ajustado.
- **Intervalo de predição (95%):** apresenta a estimativa acompanhada de seu intervalo de incerteza para uma nova observação individual.
- **Resíduos padronizados:** apresenta o posicionamento da estimativa em relação à distribuição dos resíduos do modelo.
- **Interface interativa:** disponibiliza os campos de entrada e os resultados por meio de uma aplicação desenvolvida em Streamlit.

## Tecnologias Utilizadas

| Tecnologia | Aplicação                              |
| ---------- | -------------------------------------- |
| IBM SPSS   | Análise estatística e ajuste do modelo |
| Python     | Desenvolvimento da aplicação           |
| Pandas     | Manipulação e leitura dos dados        |
| Streamlit  | Construção da interface interativa     |

## Como Executar Localmente

**Pré-requisito:** ter o [`uv`](https://docs.astral.sh/uv/) (https://docs.astral.sh/uv/) instalado.

**1. Clone o repositório:**

```bash
git clone https://github.com/joao-rod/calculator-bio-ii.git
cd calculator-bio-ii
```

**2. Instale as dependências:**

```bash
uv sync
```

**3. Ative o ambiente virtual:**

```bash
source .venv/bin/activate
```

**4. Execute a aplicação:**

```bash
streamlit run app.py
```

---

<p align="center">
  <img src="static/logo-ppgcs.png" alt="PPGCS" height="65">
  &nbsp;&nbsp;&nbsp;
  <img src="static/logo-unimontes.png" alt="Unimontes" height="65">
</p>

<p align="center">
  Programa de Pós-Graduação em Ciências da Saúde (PPGCS)<br>
  Universidade Estadual de Montes Claros (Unimontes)
</p>