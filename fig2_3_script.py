"""
Figures 2-3: overall RMSE of the base and process mining (+PM) version of each model.

Input  : results_all_models_{YEAR}.csv  (written by the experiment notebook of each year)
Output : dot_{YEAR}.png
Usage  : python fig2_3_dotplot.py   (run in the folder that contains the CSV files)
"""
import re
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import pandas as pd

YEARS = [2022, 2024]
COLOR = '#003876'
plt.rcParams.update({'font.family': 'serif',
                     'font.serif': ['Times New Roman', 'Liberation Serif', 'DejaVu Serif'],
                     'mathtext.fontset': 'stix', 'font.size': 11})
clean = lambda s: re.sub(r'\s*\([^)]*\)', '', str(s)).strip()


def plot_dot(year):
    res = pd.read_csv(f'results_all_models_{year}.csv')
    res = res[~res['Model'].str.contains('Naive')]
    base = {clean(m[:-len(' (Base)')]): r for m, r in zip(res['Model'], res['RMSE']) if m.endswith('(Base)')}
    pm = {clean(m[:-len(' + PM')]): r for m, r in zip(res['Model'], res['RMSE']) if m.endswith('+ PM')}
    models = sorted(base, key=base.get)

    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    for i, m in enumerate(models):
        if m in pm:
            ax.plot([base[m], pm[m]], [i, i], color='#b0b7c3', lw=1.6, zorder=1)
        ax.scatter(base[m], i, s=46, facecolors='white', edgecolors=COLOR, lw=1.5, zorder=3)
        if m in pm:
            ax.scatter(pm[m], i, s=30, color=COLOR, zorder=4)
    ax.set_yticks(range(len(models)))
    ax.set_yticklabels(models)
    ax.invert_yaxis()
    ax.set_xlabel('Overall RMSE (kWh)')
    ax.grid(axis='x', ls='--', alpha=0.4)
    for sp in ['top', 'right']:
        ax.spines[sp].set_visible(False)
    handles = [Line2D([], [], ls='', marker='o', ms=7, mfc='white', mec=COLOR, mew=1.5, label='Base'),
               Line2D([], [], ls='', marker='o', ms=5.5, color=COLOR, label='+ PM')]
    ax.legend(handles=handles, loc='lower center', bbox_to_anchor=(0.5, 1.0), ncol=2,
              frameon=False, handletextpad=0.3, columnspacing=1.8)
    plt.tight_layout()
    plt.savefig(f'dot_{year}.png', dpi=300)
    plt.close()


if __name__ == '__main__':
    for y in YEARS:
        plot_dot(y)
        print(f'saved dot_{y}.png')
