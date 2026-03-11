import pandas as pd
from rapidfuzz import process, utils
from unidecode import unidecode

def limpar_texto(texto):
    if not isinstance(texto, str): return ""
    return unidecode(texto).strip().lower()

def padronizar_com_fuzzy(df, coluna, threshold=70):
    # 1. Limpeza inicial, remove acentos e torna tudo em minúsculo
    df['temp_limpa'] = df[coluna].apply(limpar_texto)
    
    # 2. Pegamos os termos únicos e sua contagem (frequência)
    # Isso ajuda a definir que a palavra que mais aparece é a "correta"
    contagem = df['temp_limpa'].value_counts()
    termos_unicos = contagem.index.tolist()
    
    mapeamento = {}
    ja_processados = set()# Para evitar processar o mesmo termo mais de uma vez criamos um conjunto de dados distintos

    for termo in termos_unicos:
        if termo in ja_processados:
            continue
            
        # Encontramos todos os "primos" dessa palavra na lista
        matches = process.extract(termo, termos_unicos, score_cutoff=threshold)
        
        # O termo que mais aparece (o primeiro do loop) vira o padrão para todos os matches
        for match_termo, score, index in matches:
            if match_termo not in mapeamento:
                mapeamento[match_termo] = termo
                ja_processados.add(match_termo)

    # 3. Criamos a coluna final
    df[f'{coluna}_padronizada'] = df['temp_limpa'].map(mapeamento)
    df.drop(columns=['temp_limpa'], inplace=True)
    return df

# Teste
dados = {
    'produto': ['arroz', 'arrois', 'Arros', 'Arroz Branco', 'feijão', 'feijao', 'feijão preto', 'arroz']
}
df = pd.DataFrame(dados)

# Baixei o threshold para 70 para ser mais "agressivo" com erros como 'arrois'
df_resultado = padronizar_com_fuzzy(df, 'produto', threshold=70)

print(df_resultado)