"""
Figures 6-7: median building-level CV(RMSE) by building type and model configuration.
CV(RMSE) of a building = RMSE of the building / its mean consumption in the test period x 100.

Input  : category_cv_rmse_median_{YEAR}.csv  (median CV(RMSE) per building type and model)
         category_sample_sizes_{YEAR}.csv    (number of buildings per building type)
         both written by the experiment notebook of each year
Output : cv_heatmap_{YEAR}.png
Usage  : python fig6_7_script.py   (run in the folder that contains the CSV files)
"""
import re
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

YEARS = [2022, 2024]
sns.set_theme(style='whitegrid')


def plot_heatmap(year):
    cv_pivot = pd.read_csv(f'category_cv_rmse_median_{year}.csv', index_col=0)
    n_tbl = pd.read_csv(f'category_sample_sizes_{year}.csv', index_col=0)
    cv_pivot.index = [f"{g} (n={n_tbl.loc[g, 'n_buildings']})" for g in cv_pivot.index]

    fig, ax = plt.subplots(figsize=(max(8, cv_pivot.shape[1] * 0.9), max(5, len(cv_pivot) * 0.5)))
    sns.heatmap(cv_pivot, annot=True, fmt='.1f', cmap='RdYlGn_r', linewidths=0.5,
                cbar_kws={'label': 'Median building CV(RMSE) (%)'}, ax=ax)
    ax.set_xticklabels([re.sub(r'\s*\([^)]*\)', '', t.get_text()) for t in ax.get_xticklabels()],
                       rotation=45, ha='right')
    ax.set_xlabel('')
    ax.set_ylabel('Building Type (number of buildings)')
    plt.tight_layout()
    plt.savefig(f'cv_heatmap_{year}.png', dpi=200, bbox_inches='tight')
    plt.close()


if __name__ == '__main__':
    for y in YEARS:
        plot_heatmap(y)
        print(f'saved cv_heatmap_{y}.png')
