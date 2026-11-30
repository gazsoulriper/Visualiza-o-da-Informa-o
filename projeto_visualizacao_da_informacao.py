"""
Projeto da Disciplina: Visualização da Informação
Análise e Visualização da Série Histórica da Taxa de Câmbio USD/BRL (2010–2019)

Unidades contempladas neste código:
1. Visualização de Informação Temporal -> Gráfico de Linhas com Média Móvel
2. Visualização com Gráficos da Estatística Descritiva -> Gráfico de Barras com Desvio-Padrão
3. Visualização de Informação Hierárquica -> Diagrama Sunburst (Ano -> Semestre)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.cm as cm
import matplotlib.colors as mcolors
import seaborn as sns


def carregar_e_preparar_dados(caminho_csv: str = 'USD_BRL_hist.csv') -> pd.DataFrame:
    """Lê o dataset original, converte datas e cria colunas derivadas."""
    df = pd.read_csv(caminho_csv)
    df['Data_dt'] = pd.to_datetime(df['Data'], format='%d.%m.%Y')
    df = df.sort_values('Data_dt').reset_index(drop=True)

    # Atributos temporais e hierárquicos
    df['Ano'] = df['Data_dt'].dt.year
    df['Semestre'] = np.where(df['Data_dt'].dt.month <= 6, 'S1', 'S2')

    # Suavização por média móvel (90 dias úteis) e oscilação diária absoluta
    df['Media_Movel_90d'] = df['USD_BRL'].rolling(window=90).mean()
    df['Var_Abs_Diaria'] = df['USD_BRL'].diff().abs().fillna(0)
    return df


def gerar_plot1_temporal(df: pd.DataFrame) -> None:
    """Unidade: Visualização de Informação Temporal (Gráfico de Linhas)."""
    fig, ax = plt.subplots(figsize=(11, 5.2), dpi=150)

    ax.plot(
        df['Data_dt'], df['USD_BRL'],
        color='#1f77b4', alpha=0.55, linewidth=1.0,
        label='Cotação Diária (USD/BRL)'
    )
    ax.plot(
        df['Data_dt'], df['Media_Movel_90d'],
        color='#d62728', linewidth=2.2,
        label='Média Móvel (90 dias úteis)'
    )

    # Identificação da mínima e máxima históricas da amostra
    min_idx = df['USD_BRL'].idxmin()
    max_idx = df['USD_BRL'].idxmax()

    ax.scatter(
        df.loc[min_idx, 'Data_dt'], df.loc[min_idx, 'USD_BRL'],
        color='#2ca02c', s=65, zorder=5
    )
    ax.annotate(
        f"Mínima: R$ {df.loc[min_idx, 'USD_BRL']:.4f}\n({df.loc[min_idx, 'Data']})",
        xy=(df.loc[min_idx, 'Data_dt'], df.loc[min_idx, 'USD_BRL']),
        xytext=(pd.Timestamp('2012-06-01'), 1.50),
        arrowprops=dict(arrowstyle='->', color='#1e701e', lw=1.3),
        fontsize=9.5, fontweight='bold', color='#1e701e',
        bbox=dict(boxstyle='round,pad=0.25', facecolor='white', edgecolor='#2ca02c', alpha=0.95)
    )

    ax.scatter(
        df.loc[max_idx, 'Data_dt'], df.loc[max_idx, 'USD_BRL'],
        color='#8c1d40', s=65, zorder=5
    )
    ax.annotate(
        f"Máxima: R$ {df.loc[max_idx, 'USD_BRL']:.4f}\n({df.loc[max_idx, 'Data']})",
        xy=(df.loc[max_idx, 'Data_dt'], df.loc[max_idx, 'USD_BRL']),
        xytext=(pd.Timestamp('2016-10-01'), 4.08),
        arrowprops=dict(arrowstyle='->', color='#8c1d40', lw=1.3),
        fontsize=9.5, fontweight='bold', color='#8c1d40',
        bbox=dict(boxstyle='round,pad=0.25', facecolor='white', edgecolor='#8c1d40', alpha=0.95)
    )

    ax.set_title(
        'Evolução Temporal da Taxa de Câmbio USD/BRL (2010–2019)',
        fontsize=13.5, fontweight='bold', pad=12
    )
    ax.set_xlabel('Ano', fontsize=11)
    ax.set_ylabel('Cotação (Reais por US$ 1,00)', fontsize=11)
    ax.set_ylim(1.35, 4.50)
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    ax.legend(loc='upper left', frameon=True, fontsize=10)

    plt.tight_layout()
    plt.savefig('plot1_temporal_linhas.png', dpi=150)
    plt.show()


def gerar_plot2_estatistica_descritiva(df: pd.DataFrame) -> None:
    """Unidade: Gráficos da Estatística Descritiva (Gráfico de Barras com Desvio-Padrão)."""
    yearly = df.groupby('Ano')['USD_BRL'].agg(['mean', 'std']).reset_index()

    fig, ax = plt.subplots(figsize=(10.5, 5.2), dpi=150)
    bars = ax.bar(
        yearly['Ano'].astype(str), yearly['mean'],
        yerr=yearly['std'], capsize=5,
        color=sns.color_palette('Blues_d', len(yearly)),
        edgecolor='#1a3a5c', linewidth=0.8,
        error_kw=dict(ecolor='#d62728', lw=1.5)
    )

    for bar, (_, row) in zip(bars, yearly.iterrows()):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            row['mean'] + row['std'] + 0.07,
            f"R$ {row['mean']:.2f}",
            ha='center', va='bottom',
            fontsize=9.5, fontweight='bold', color='#222222'
        )

    overall_mean = df['USD_BRL'].mean()
    ax.axhline(
        overall_mean, color='#ff7f0e', linestyle='--', linewidth=1.8,
        label=f'Média da Década (R$ {overall_mean:.2f}) | Barras de erro = ±1 Desvio-Padrão'
    )

    ax.set_ylim(0, 4.75)
    ax.set_title(
        'Estatística Descritiva: Cotação Média Anual e Volatilidade (Desvio-Padrão) do USD/BRL',
        fontsize=13, fontweight='bold', pad=12
    )
    ax.set_xlabel('Ano', fontsize=11)
    ax.set_ylabel('Cotação Média Anual (R$)', fontsize=11)
    ax.legend(loc='upper left', frameon=True, fontsize=10)

    plt.tight_layout()
    plt.savefig('plot2_estatistica_barras.png', dpi=150)
    plt.show()


def gerar_plot3_hierarquica_sunburst(df: pd.DataFrame) -> None:
    """Unidade: Visualização de Informação Hierárquica (Sunburst: Ano -> Semestre)."""
    ano_grp = df.groupby('Ano').agg(
        vol=('Var_Abs_Diaria', 'sum'),
        media=('USD_BRL', 'mean')
    ).reset_index()

    sem_grp = df.groupby(['Ano', 'Semestre']).agg(
        vol=('Var_Abs_Diaria', 'sum'),
        media=('USD_BRL', 'mean')
    ).reset_index()

    norm = mcolors.Normalize(vmin=df['USD_BRL'].min(), vmax=df['USD_BRL'].max())
    cmap = cm.YlOrRd

    fig, ax = plt.subplots(figsize=(9.5, 7.2), dpi=150)

    # Anel interno: Nível 1 da hierarquia (Anos)
    inner_colors = [cmap(norm(m)) for m in ano_grp['media']]
    _, texts_in = ax.pie(
        ano_grp['vol'],
        radius=0.68,
        labels=ano_grp['Ano'].astype(str),
        labeldistance=0.72,
        colors=inner_colors,
        wedgeprops=dict(width=0.34, edgecolor='white', linewidth=1.8),
        textprops=dict(fontsize=9.5, fontweight='bold'),
        startangle=90,
        counterclock=False
    )
    for txt, m in zip(texts_in, ano_grp['media']):
        txt.set_color('white' if m > 3.55 else '#1a1a1a')

    # Anel externo: Nível 2 da hierarquia (Semestres S1 e S2)
    outer_colors = [cmap(norm(m)) for m in sem_grp['media']]
    outer_labels = [
        f"{r['Semestre']}\n({r['vol']:.1f})" if r['vol'] >= 3.2 else r['Semestre']
        for _, r in sem_grp.iterrows()
    ]
    _, texts_out = ax.pie(
        sem_grp['vol'],
        radius=1.02,
        labels=outer_labels,
        labeldistance=0.83,
        colors=outer_colors,
        wedgeprops=dict(width=0.34, edgecolor='white', linewidth=1.2),
        textprops=dict(fontsize=8.2, fontweight='bold'),
        startangle=90,
        counterclock=False
    )
    for txt, m in zip(texts_out, sem_grp['media']):
        txt.set_color('white' if m > 3.55 else '#1a1a1a')

    sm = cm.ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])
    cbar = plt.colorbar(sm, ax=ax, shrink=0.75, pad=0.03)
    cbar.set_label('Cotação Média no Período (R$)', fontsize=10.5)

    ax.set_title(
        'Visualização Hierárquica (Sunburst): Oscilação Cambial Acumulada por Ano e Semestre\n'
        '(Tamanho da fatia = Soma das variações diárias | Cor = Cotação média)',
        fontsize=12.5, fontweight='bold', pad=14
    )

    plt.tight_layout()
    plt.savefig('plot3_hierarquica_sunburst.png', dpi=150)
    plt.show()


if __name__ == '__main__':
    sns.set_theme(style='whitegrid')
    plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
    plt.rcParams['axes.edgecolor'] = '#CCCCCC'

    dados = carregar_e_preparar_dados('USD_BRL_hist.csv')
    print(f"Dataset carregado com sucesso: {len(dados)} registros ({dados['Data'].iloc[0]} a {dados['Data'].iloc[-1]}).")

    gerar_plot1_temporal(dados)
    gerar_plot2_estatistica_descritiva(dados)
    gerar_plot3_hierarquica_sunburst(dados)
