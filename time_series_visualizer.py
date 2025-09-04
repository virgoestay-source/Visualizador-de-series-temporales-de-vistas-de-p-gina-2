import numpy as np
# Parche para compatibilidad con seaborn y numpy >= 1.20
if not hasattr(np, "float"):
    np.float = float

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import calendar
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')

# Limpieza: eliminar los 2.5% valores inferiores y superiores
lower = df['value'].quantile(0.025)
upper = df['value'].quantile(0.975)
df = df[(df['value'] >= lower) & (df['value'] <= upper)]

# 2) draw_line_plot

def draw_line_plot():
    # usa copia para no modificar df global
    df_line = df.copy()

    fig, ax = plt.subplots(figsize=(15, 5))
    ax.plot(df_line.index, df_line['value'], color='red', linewidth=1)
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    # guardamos y devolvemos figura
    fig.savefig('line_plot.png')
    return fig

# 3) draw_bar_plot

def draw_bar_plot():
    # copia para no alterar df global
    df_bar = df.copy()

    # extraer año y mes (numérico)
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month

    # agrupar por año y mes, calcular promedio diario de cada mes por año
    df_grouped = df_bar.groupby(['year', 'month'])['value'].mean().unstack()

    # renombrar columnas de número de mes a nombre (Jan..Dec)
    df_grouped.columns = [calendar.month_name[m] for m in df_grouped.columns]

    # graficar barras agrupadas por años (cada barra del grupo = mes)
    ax = df_grouped.plot(kind='bar', figsize=(12, 8))
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months')

    fig = ax.get_figure()
    fig.savefig('bar_plot.png')
    return fig

# 4) draw_box_plot

def draw_box_plot():
    # copia para no modificar df global
    df_box = df.copy().reset_index()

    # columnas 'year' y 'month' (abreviado)
    df_box['year'] = df_box['date'].dt.year
    df_box['month'] = df_box['date'].dt.strftime('%b')  # Jan, Feb, ...

    # orden meses de Jan a Dec para el boxplot
    month_order = [calendar.month_abbr[i] for i in range(1, 13)]  # ['Jan',..,'Dec']

    # preparar figura con 2 subplots horizontalmente
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    # Year-wise box plot (trend)
    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    # Month-wise box plot (seasonality)
    sns.boxplot(x='month', y='value', data=df_box, order=month_order, ax=axes[1])
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    fig.savefig('box_plot.png')
    return fig

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
#df = None

# Clean data
#df = None


#def draw_line_plot():
    # Draw line plot





    # Save image and return fig (don't change this part)
    #fig.savefig('line_plot.png')
    #return fig

#def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    #df_bar = None

    # Draw bar plot





    # Save image and return fig (don't change this part)
    #fig.savefig('bar_plot.png')
    #return fig

#def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    #df_box = df.copy()
    #df_box.reset_index(inplace=True)
    #df_box['year'] = [d.year for d in df_box.date]
    #df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Draw box plots (using Seaborn)





    # Save image and return fig (don't change this part)
    #fig.savefig('box_plot.png')
    #return fig
