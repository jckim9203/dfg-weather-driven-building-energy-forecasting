"""
Figures 4-5: RMSE change from adding process mining features, with Bonferroni-adjusted
99.75% two-way cluster bootstrap intervals.

Input  : bootstrap_ci_{YEAR}.csv  (written by the experiment notebook of each year;
         columns Model, Delta_pct, CIadj_lo, CIadj_hi)
Output : ci_{YEAR}.png
Usage  : python fig4_5_bootstrap_ci.py   (run in the folder that contains the CSV files)
"""
import re
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

YEARS = [2022, 2024]
plt.rcParams.update({'font.family': 'serif',
                     'font.serif': ['Times New Roman', 'Liberation Serif', 'DejaVu Serif'],
                     'mathtext.fontset': 'stix', 'font.size': 11})
clean = lambda s: re.sub(r'\s*\([^)]*\)', '', str(s)).strip()


def plot_ci(year):
    ci = pd.read_csv(f'bootstrap_ci_{year}.csv').sort_values('Delta_pct').reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    for i, r in ci.iterrows():
        # blue: interval entirely below zero, red: entirely above zero, grey: includes zero
        col = '#003876' if r['CIadj_hi'] < 0 else ('#dc143c' if r['CIadj_lo'] > 0 else '#7f8c8d')
        ax.plot([r['CIadj_lo'], r['CIadj_hi']], [i, i], color=col, lw=2)
        ax.scatter(r['Delta_pct'], i, color=col, s=46, zorder=3)
    ax.axvline(0, color='black', lw=1, ls='--')
    ax.set_yticks(range(len(ci)))
    ax.set_yticklabels([clean(m) for m in ci['Model']])
    ax.invert_yaxis()
    ax.set_xlabel('RMSE change from adding process mining features (%)\n'
                  'with Bonferroni-adjusted 99.75% two-way cluster bootstrap interval')
    ax.grid(axis='x', ls='--', alpha=0.4)
    for sp in ['top', 'right']:
        ax.spines[sp].set_visible(False)
    plt.tight_layout()
    plt.savefig(f'ci_{year}.png', dpi=300)
    plt.close()


if __name__ == '__main__':
    for y in YEARS:
        plot_ci(y)
        print(f'saved ci_{y}.png')
