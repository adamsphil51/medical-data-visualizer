import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def draw_heat_map():
    # Read the data
    df = pd.read_csv('medical_examination.csv')

    # Clean the data
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]

    # Calculate correlation matrix
    corr = df_heat.corr()

    # Generate a mask for the upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # Set up the matplotlib figure
    fig, ax = plt.subplots(figsize=(12, 10))

    # Draw the heatmap using seaborn
    sns.heatmap(corr, mask=mask, annot=True, fmt=".1f", center=0, linewidths=.5, cbar_kws={"shrink": .5}, ax=ax)

    return fig
