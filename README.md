# Visualização da Informação — Taxa de Câmbio USD/BRL (2010–2019)

Implementação em Python para visualização de dados da cotação diária do dólar comercial frente ao real (`USD_BRL_hist.csv`, com 2.608 dias úteis).

## O que o código faz
O script processa e ordena cronologicamente a série histórica, exibe o resumo estatístico no terminal e exporta três gráficos em alta resolução:
1. **Visualização Temporal (Gráfico de Linhas):** evolução diária da cotação acompanhada de média móvel de 90 dias úteis e destaque dos extremos da década.
2. **Estatística Descritiva (Gráfico de Barras):** comparação da cotação média anual com barras de erro (±1 desvio-padrão) para evidenciar a volatilidade intranual.
3. **Visualização Hierárquica (Sunburst):** distribuição da oscilação cambial acumulada e cotação média subdividida por Ano e Semestre (`S1` e `S2`).

## Tecnologias e Execução
* **Bibliotecas:** `pandas`, `numpy`, `matplotlib`, `seaborn`
* **Como rodar:** mantenha o arquivo `USD_BRL_hist.csv` na mesma pasta do script e execute:

```bash
pip install pandas numpy matplotlib seaborn
python projeto_visualizacao_da_informacao.py
```
