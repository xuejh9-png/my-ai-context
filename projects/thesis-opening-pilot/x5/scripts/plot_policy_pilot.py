"""Optional aggregate-only figure; matplotlib is not needed to run the experiment."""
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def plot(out):
    with (out / 'policy_values.csv').open() as f:
        values = [r for r in csv.DictReader(f) if r['seed'] == '20261029']
    with (out / 'paired_contrasts.csv').open() as f:
        comparisons = [r for r in csv.DictReader(f) if r['seed'] == '20261029'
                       and float(r['quota']) == .2 and r['left'] == 'uplift']
    names = {'random': 'Random', 'purchase_probability': 'Purchase probability (no SMS)',
             'history_spend': 'Historical spend', 'uplift': 'Predicted incremental effect'}
    colors = {'random': '#7D8691', 'purchase_probability': '#C9862B',
              'history_spend': '#3466A4', 'uplift': '#087F70'}
    plt.rcParams.update({'font.size': 10, 'axes.spines.top': False,
                         'axes.spines.right': False, 'savefig.facecolor': 'white'})
    fig, axes = plt.subplots(1, 2, figsize=(13.2, 5.5), gridspec_kw={'width_ratios': [1.35, 1]})
    for offset, policy in zip([-1.2, -.4, .4, 1.2], names):
        rows = [r for r in values if r['policy'] == policy]
        x = [float(r['quota']) * 100 + offset for r in rows]
        y = [float(r['estimate']) * 10000 for r in rows]
        err = [[(float(r['estimate']) - float(r['ci_low'])) * 10000 for r in rows],
               [(float(r['ci_high']) - float(r['estimate'])) * 10000 for r in rows]]
        axes[0].errorbar(x, y, yerr=err, marker='o', markersize=4, capsize=3,
                         linewidth=1.8, color=colors[policy], label=names[policy])
    axes[0].set(xlabel='Customers contacted (%)', ylabel='Additional purchasers per 10,000 eligible customers',
                title='Four selection strategies', xticks=[10, 20, 30, 50])
    axes[0].legend(frameon=False, fontsize=8.4, loc='upper left')
    axes[0].grid(axis='y', alpha=.15)
    for i, row in enumerate(comparisons):
        x = float(row['estimate']) * 10000
        lo, hi = float(row['ci_low']) * 10000, float(row['ci_high']) * 10000
        axes[1].errorbar(x, i, xerr=[[x - lo], [hi - x]], fmt='o', capsize=5,
                         color=colors[row['right']], markersize=6)
        axes[1].text(x, i + .16, f'{x:.1f} [{lo:.1f}, {hi:.1f}]', ha='center', fontsize=9)
    axes[1].set(yticks=range(len(comparisons)),
                yticklabels=[f"Uplift minus\n{names[r['right']]}" for r in comparisons],
                xlabel='Additional purchasers per 10,000 eligible customers',
                title='Paired comparisons at 20% contact quota', ylim=(-.45, 2.55))
    axes[1].axvline(0, color='#999999', linewidth=1, linestyle='--')
    axes[1].set_xlim(-5, max(float(r['ci_high']) * 10000 for r in comparisons) + 12)
    axes[1].grid(axis='x', alpha=.15)
    fig.suptitle('X5 RetailHero: first held-out policy experiment', fontsize=15, fontweight='bold', y=.97)
    fig.text(.5, .025, '100,020 held-out customers | AIPW | pointwise 95% intervals | conditional on near-random assignment',
             ha='center', fontsize=9, color='#555555')
    fig.tight_layout(rect=(0, .07, 1, .91), w_pad=2.5)
    fig.savefig(out / 'policy_comparison.png', dpi=180)
    fig.savefig(out / 'policy_comparison.svg')
    # Matplotlib's multiline SVG path values end in spaces; keep generated text clean.
    svg = out / 'policy_comparison.svg'
    svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines()) + '\n')
    plt.close(fig)


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--out-dir', type=Path, required=True)
    plot(p.parse_args().out_dir)
