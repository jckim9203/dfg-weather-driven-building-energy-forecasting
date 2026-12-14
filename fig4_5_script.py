"""
Figures 4-5: RMSE change from adding process mining features, with Bonferroni-adjusted
99.75% two-way cluster bootstrap intervals (20 comparisons).

Input  : bootstrap_ci_{YEAR}.csv  (written by the experiment notebook of each year;
         columns Model, Delta_pct, CIadj_lo, CIadj_hi, Adjusted)
Output : ci_{YEAR}.png
Usage  : python fig4_5_script.py   (run in the folder that contains the CSV files)
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

YEARS = [2022, 2024]
N_COMP = 20      # 10 models x 2 years
ALPHA = 0.05
sns.set_theme(style='whitegrid')


def plot_ci(year):
    ci_df = pd.read_csv(f'bootstrap_ci_{year}.csv').sort_values('Delta_pct').reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(7, max(3, len(ci_df) * 0.55)))
    for i, r in ci_df.iterrows():
        # blue: improvement whose interval excludes zero, red: degradation whose interval excludes zero
        col = '#003876' if r['Adjusted'] == 'improve' else ('#dc143c' if r['Adjusted'] == 'worsen' else '#95a5a6')
        ax.plot([r['CIadj_lo'], r['CIadj_hi']], [i, i], color=col, lw=2)
        ax.scatter(r['Delta_pct'], i, color=col, s=60, zorder=3)
    ax.axvline(0, color='black', lw=1, ls='--')
    ax.set_yticks(range(len(ci_df)))
    ax.set_yticklabels(ci_df['Model'])
    ax.set_xlabel(f'RMSE change from adding PM features (%)\n'
                  f'{100 * (1 - ALPHA / N_COMP):.2f}% two-way cluster bootstrap CI (Bonferroni, {N_COMP} comparisons)')
    for s in ['top', 'right']:
        ax.spines[s].set_visible(False)
    plt.tight_layout()
    plt.savefig(f'ci_{year}.png', dpi=200, bbox_inches='tight')
    plt.close()


if __name__ == '__main__':
    for y in YEARS:
        plot_ci(y)
        print(f'saved ci_{y}.png')
