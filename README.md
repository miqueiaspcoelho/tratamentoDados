# 🧹 Data Cleaning: Padronização com Fuzzy Matching

Este projeto demonstra como utilizar Python para limpar bases de dados "bagunçadas", onde um mesmo item aparece escrito de diversas formas devido a erros humanos (ex: *arroz, arrois, Arros*).

## 📌 O Problema
Em bancos de dados reais, a entrada de dados manual raramente é perfeita. Erros de digitação, falta de acentuação e variações gráficas criam "duplicatas invisíveis". Isso estraga qualquer análise estatística, pois o computador entende "arroz" e "arrois" como dois produtos completamente diferentes.

## 🛠️ A Solução: Fuzzy Matching
Diferente de uma busca exata (onde `A == B`), o **Fuzzy Matching** (correspondência difusa) utiliza a lógica de **Distância de Levenshtein** para calcular a similaridade entre duas strings.

O algoritmo conta quantas edições (inserções, deleções ou substituições de letras) são necessárias para transformar uma palavra em outra. Quanto menos edições, maior o score de similaridade (de 0 a 100).

---

## 🚀 Como Executar o Projeto (Passo a Passo)

Siga estas etapas para preparar seu ambiente e rodar o script de limpeza:

### 1. Preparar o ambiente
O ambiente virtual isola as bibliotecas deste projeto das demais do seu computador.
A ativação do ambiente virtual é necessária para isntalar as bibliotecas necessárias.
Instale as dependências do projeto
* **Windows:**
  ```bash
  python -m venv venv
  .\venv\Scripts\activate
  pip install pandas rapidfuzz unidecode
  ```

### 🧠 O Fluxo de Tratamento (Pipeline)

O script executa as seguintes etapas lógicas para garantir a melhor limpeza:

1. **Normalização:** Converte todo o texto para minúsculo e remove espaços em branco inúteis no início e no fim.
2. **Remoção de Ruído:** Utiliza a biblioteca `unidecode` para padronizar palavras com e sem acento (ex: "feijão" vira "feijao").
3. **Cálculo de Frequência:** Identifica qual termo aparece mais vezes na base de dados. O script assume que a grafia mais frequente é a "correta" ou a preferencial para o agrupamento.
4. **Agrupamento Fuzzy:** Compara os termos únicos entre si. Se a similaridade calculada for superior ao **Threshold** definido, o erro de digitação é automaticamente substituído pelo termo correto.

---

### 📊 O que é o "Threshold"?

O *Threshold* (limiar) é o nível de rigor do seu filtro de similaridade:

* **Threshold 90+:** Muito rígido. Só agrupa palavras que são quase idênticas.
* **Threshold 70-80:** O "ponto ideal" para capturar erros de digitação comuns (como trocar 'z' por 's' ou 'is').
* **Threshold < 60:** Muito agressivo. Pode acabar agrupando palavras com significados diferentes (ex: "maca" e "maçã" podem ser consideradas a mesma coisa).

---

### 📝 Exemplo de Resultado Final

| Dado Original | Padronizado (Fuzzy 75) | Motivo |
| :--- | :--- | :--- |
| **Arroz** | arroz | Termo mestre (mais frequente) |
| **arrois** | arroz | Erro de fonética/grafia capturado |
| **Arros** | arroz | Erro de caixa alta e grafia capturado |
| **feijão** | feijao | Normalização de acento |

# Conclusão
O presente projeto tem aplicabilidade para o tratamento de dados, podendo ser adaptado para ler dados vindos de csv, banco de dados, txt ou outros formatos.
    