# 🛡️ Foco Técnico: Álgebra Linear — Proteção de Dados & Modelagem Preditiva

> **Result:** LGPD-oriented data masking via linear algebra transformation: model precision preserved at 100% of the original, with identical error metrics after masking in this experiment. Masking alone does not by itself guarantee LGPD compliance.

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.2+-orange.svg)](https://scikit-learn.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458.svg)](https://pandas.pydata.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 📌 Descrição do Projeto

Este projeto consiste na solução analítica e na modelagem preditiva desenvolvida para a companhia **"Seguradora Seguro Certo"**. O objetivo principal é aplicar conceitos fundamentais de **Álgebra Linear** e **Machine Learning** para resolver quatro tarefas estratégicas do negócio:

1. **Segmentação e Encontrar Clientes Similares ($k$NN):** Agrupamento para campanhas de marketing direcionadas.
2. **Previsão de Elegibilidade a Benefícios (Classificação Binária):** Avaliação de probabilidade de concessão de seguro.
3. **Previsão da Quantidade de Pagamentos (Regressão Linear):** Cálculo analítico dos pesos ($w$) via Mínimos Quadrados.
4. **Proteção de Dados Sensíveis (Mascaramento/LGPD):** Ofuscação de dados por transformação matricial ($XP$) mantendo 100% da precisão preditiva do modelo neste experimento.

---

## 🛠️ Tecnologias & Ferramentas Utilizadas

* **Linguagem:** Python
* **Análise & Manipulação de Dados:** `Pandas`, `NumPy`
* **Machine Learning:** `Scikit-Learn` (`NearestNeighbors`, `StandardScaler`, `train_test_split`)
* **Visualização de Dados:** `Matplotlib`, `Seaborn`
* **Ambiente:** Jupyter Notebook / Visual Studio Code

---

## 💡 Principais Insights & Hipóteses Formuladas

### 1. O Impacto Crítico do Escalonamento em Algoritmos de Distância
* **Sem Escalonamento:** A variável `income` (com ordem de grandeza na casa das dezenas de milhares) dominou mais de **99% do cálculo da distância Euclidiana e Manhattan**, tornando irrelevantes as demais características (`age`, `children`, `days_employed`).
* **Com Escalonamento (`StandardScaler`):** A normalização igualou a variância das variáveis, permitindo que o modelo $k$NN identificasse vizinhos verdadeiramente semelhantes em todas as dimensões.
* **Métrica de Distância:** A transição entre distância *Euclidiana* e *Manhattan* alterou minimamente o ranking dos vizinhos mais próximos, indicando que o problema central era a escala e não a métrica.

### 2. Desempenho da Classificação Binária ($k$NN)
* **Com Dados Escalados:** O modelo alcançou um excelente **F1-Score de ~0,92** ($k=1$), mantendo alta performance em todos os valores de $k$ testados.
* **Sem Dados Escalados:** Conforme $k$ aumentou, o F1-Score do modelo não escalado caiu drasticamente para **0,13**, evidenciando o colapso da predição pela ausência de normalização.

### 3. Mascaramento de Dados e Invariância Matemática (Álgebra Linear)
Para apoiar requisitos de privacidade (como os da LGPD) sem perder poder preditivo, multiplicou-se a matriz de características $X$ por uma matriz aleatória invertível $P$, gerando os dados ofuscados $X' = XP$.

* **Prova Analítica:** Demonstrou-se matematicamente que a Regressão Linear é invariante a essa transformação: os novos pesos $w' = P^{-1}w$ geram previsões idênticas $X'w' = XP P^{-1}w = Xw$.
* **Validação Empírica:** As métricas de erro (MSE, RMSE e MAE) calculadas sobre os dados originais e sobre os dados mascarados foram **idênticas até a 15ª casa decimal**, indicando que a ofuscação matricial preservou a capacidade preditiva neste experimento. Isso, por si só, não garante conformidade com a LGPD, que também depende de governança, base legal e controles de acesso.

---

## 📊 Visualizações dos Resultados

### 1. Impacto do Escalonamento no F1-Score ($k$NN)
![Impacto do Escalonamento](knn_scaling_impact.png)

### 2. Curva de F1-Score por Valor de $k$
![F1 Score kNN](knn_f1_score.png)

### 3. Invariância do Erro após Ofuscação Matricial
![Invariância da Ofuscação](obfuscation_invariance.png)

---

## 📂 Estrutura do Repositório

```text
├── Foco_Tecnico_Algebra_Linear.ipynb  # Notebook principal com todo o pipeline
├── insurance_us.csv                   # Base de dados dos clientes da seguradora
├── knn_f1_score.png                   # Gráfico de F1-Score vs k
├── knn_scaling_impact.png             # Gráfico do impacto do escalonamento
├── obfuscation_invariance.png         # Gráfico de invariância da ofuscação
├── requirements.txt                   # Dependências do projeto
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🚀 How to run / Como Executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/derikpetiz/Foco_Tecnico_Algebra_Linear.git
   cd Foco_Tecnico_Algebra_Linear
   ```
2. Instale as dependências (Python 3.12 recomendado):
   ```bash
   pip install -r requirements.txt
   ```
3. Abra e execute o notebook:
   ```bash
   jupyter notebook Foco_Tecnico_Algebra_Linear.ipynb
   ```

---

## ⚠️ Limitations / Limitações

- A transformação $XP$ é reversível se a matriz $P$ vazar: quem tiver $P$ pode recuperar $X = X'P^{-1}$. A matriz precisa ser guardada em segredo e separada dos dados mascarados.
- Mascaramento, sozinho, não garante conformidade com a LGPD nem elimina risco de reidentificação (por exemplo, combinando os dados mascarados com outras fontes); é uma técnica de apoio, não uma garantia legal.
- A invariância demonstrada vale para a Regressão Linear; modelos não lineares (árvores, $k$NN sem reescalonamento etc.) não têm a mesma garantia e precisam ser validados caso a caso.
- Os resultados vêm deste conjunto de dados e desta divisão treino/teste; outras bases, variáveis ou distribuições podem se comportar de forma diferente.

---

## 👤 Autor

**Derik Petiz** — Cientista de Dados & IA

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Derik_Petiz-blue.svg)](https://www.linkedin.com/in/derikpetiz)
[![GitHub](https://img.shields.io/badge/GitHub-derikpetiz-black.svg)](https://github.com/derikpetiz)
