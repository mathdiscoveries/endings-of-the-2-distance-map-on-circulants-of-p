"""Page-1 hero figure: endings of the 2-distance map on prime circulants.

Standalone 3.7:1 wide 3-panel banner at 300 DPI:
  Left:   Exact basin split across the direct BFS range 13 <= p <= 23.
  Middle: Concrete p=13 trajectory {+-1,+-2} -> {+-3,+-4} -> complementary diam-2 pair.
  Right:  Observed max transient vs proven bound 3(floor(p/2)-w)+2 across primes 13..29.
"""

# Standard Library
from pathlib import Path

# Third Party
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
NAVY, BLUE, ORANGE, AQUA, INK, MUTED = (
    '#142b52', '#257de0', '#e6611c', '#009e73', '#1e1e1e', '#888888'
)


def draw_circulant(ax, n, pos_steps, cx, cy, r, edge_color, lw=0.75,
                   alpha=0.80, node_s=8):
    """Draw Cay(Z/nZ, {+-s : s in pos_steps}) with all 1 <= s < n/2."""
    angles = np.linspace(np.pi / 2, np.pi / 2 - 2 * np.pi, n, endpoint=False)
    xs = cx + r * np.cos(angles)
    ys = cy + r * np.sin(angles)
    for i in range(n):
        for s in pos_steps:
            j = (i + s) % n
            ax.plot([xs[i], xs[j]], [ys[i], ys[j]],
                    color=edge_color, lw=lw, alpha=alpha, zorder=2)
    ax.scatter(xs, ys, s=node_s, color='white', edgecolors=NAVY,
               linewidths=0.7, zorder=3)


def main():
    plt.rcParams.update({
        'font.size': 8,
        'font.family': 'DejaVu Sans',
        'axes.edgecolor': '#bbbbbb',
        'axes.linewidth': 0.7,
    })
    fig = plt.figure(figsize=(7.6, 2.05), dpi=300)
    gs = fig.add_gridspec(
        1, 3, width_ratios=[1.15, 1.92, 1.38], wspace=0.22,
        left=0.055, right=0.988, top=0.83, bottom=0.21
    )

    # Panel A: Exact basin split for primes p = 13, 17, 19, 23 (log scale)
    ax0 = fig.add_subplot(gs[0, 0])
    primes = [13, 17, 19, 23]
    xs = np.arange(len(primes))
    w_bar = 0.25
    empty_c = [2] * len(primes)
    cycle_c = [p - 1 for p in primes]
    mutual_c = [(1 << ((p - 1) // 2)) - p - 1 for p in primes]
    ax0.bar(xs - w_bar, empty_c, width=w_bar, color=MUTED, label='empty (2)')
    ax0.bar(xs, cycle_c, width=w_bar, color=BLUE, label='cycle ($p-1$)')
    ax0.bar(xs + w_bar, mutual_c, width=w_bar, color=AQUA, label='diam-2 pair')
    ax0.set_yscale('log')
    ax0.set_ylim(1, 5500)
    ax0.set_xticks(xs)
    ax0.set_xticklabels([str(p) for p in primes])
    ax0.set_xlabel(r'prime order $p$', fontsize=7.4, labelpad=1)
    ax0.set_ylabel('valid circulants', fontsize=7.2, labelpad=2)
    ax0.set_title(r'A. Basins (BFS $13\leq p\leq 23$)', fontsize=7.8,
                  fontweight='bold', color=NAVY, pad=4)
    ax0.tick_params(labelsize=6.8, pad=1.5)
    ax0.spines['top'].set_visible(False)
    ax0.spines['right'].set_visible(False)
    ax0.grid(axis='y', color='#ebebeb', lw=0.5, zorder=0)
    ax0.legend(loc='upper left', frameon=False, fontsize=5.8,
               handletextpad=0.25, labelspacing=0.18, borderaxespad=0.1)

    # Panel B: Concrete p = 13 trajectory into complementary diameter-2 oscillation
    ax1 = fig.add_subplot(gs[0, 1])
    ax1.set_aspect('equal')
    ax1.set_xlim(-0.08, 4.62)
    ax1.set_ylim(-0.95, 1.12)
    ax1.axis('off')
    ax1.set_title(r'B. $p=13$ collapse: $w=4 \to 4 \to 6$ (diam-2 swap)',
                  fontsize=8.0, fontweight='bold', color=NAVY, pad=4)
    traj = [
        ({1, 2}, BLUE, r'$\{\pm 1,\pm 2\}$', r'$S_0$ ($w=4$)'),
        ({3, 4}, BLUE, r'$\{\pm 3,\pm 4\}$', r'$S_1$ ($w=4$)'),
        ({1, 5, 6}, AQUA, r'$\{\pm 1,\pm 5,\pm 6\}$', r'$S_2=G$ (diam 2)'),
        ({2, 3, 4}, ORANGE, r'$\{\pm 2,\pm 3,\pm 4\}$', r'$S_3=G^c$ (diam 2)'),
    ]
    txs = [0.42, 1.56, 2.82, 4.12]
    for x, (st, col, lbl, sub) in zip(txs, traj):
        draw_circulant(ax1, 13, st, x, 0.06, 0.37, col, lw=0.68, alpha=0.80,
                       node_s=7.5)
        ax1.text(x, -0.52, lbl, ha='center', va='center', fontsize=5.8,
                 color=INK)
        ax1.text(x, -0.78, sub, ha='center', va='center', fontsize=5.9,
                 color=col, fontweight='bold')
    for i in range(2):
        ax1.annotate('', xy=(txs[i + 1] - 0.42, 0.06),
                     xytext=(txs[i] + 0.42, 0.06),
                     arrowprops=dict(arrowstyle='-|>', color=NAVY, lw=0.85,
                                     mutation_scale=7))
    # Bidirectional swap arrows between S2 and S3
    ax1.annotate('', xy=(txs[3] - 0.38, 0.27), xytext=(txs[2] + 0.38, 0.27),
                 arrowprops=dict(arrowstyle='-|>', color=AQUA, lw=0.95,
                                 connectionstyle='arc3,rad=-0.26',
                                 mutation_scale=7.5))
    ax1.annotate('', xy=(txs[2] + 0.38, -0.15), xytext=(txs[3] - 0.38, -0.15),
                 arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=0.95,
                                 connectionstyle='arc3,rad=-0.26',
                                 mutation_scale=7.5))
    ax1.text(3.47, 0.74, r'$M(G)=G^c,\;M(G^c)=G$', ha='center', va='center',
             fontsize=6.5, color=NAVY, fontweight='bold')

    # Panel C: Observed max transient vs Theorem 2 bound (w = 4 worst case)
    ax2 = fig.add_subplot(gs[0, 2])
    ps = np.array([13, 17, 19, 23, 29])
    bounds_w4 = 3 * (ps // 2 - 4) + 2
    obs_list = []
    for p in ps:
        p = int(p)
        half = (p - 1) // 2
        pmasks = [(1 << x) | (1 << (p - x)) for x in range(1, half + 1)]
        full_mask = (1 << p) - 1
        nz_mask = full_mask ^ 1
        mx = 0
        for m in range(1 << half):
            s_mask = 0
            for i in range(half):
                if (m >> i) & 1:
                    s_mask |= pmasks[i]
            w = min(s_mask.bit_count(), (nz_mask ^ s_mask).bit_count())
            if w <= 2:
                continue
            cur = s_mask
            for t in range(3 * (p // 2 - w) + 3):
                a_mask = cur | 1
                sum_mask = 0
                tmp = a_mask
                while tmp:
                    lsb = tmp & -tmp
                    sh = lsb.bit_length() - 1
                    tmp ^= lsb
                    sum_mask |= ((a_mask << sh) | (a_mask >> (p - sh))) & full_mask
                nxt = sum_mask & ~a_mask
                comp = nz_mask ^ cur
                if sum_mask == full_mask and nxt == comp:
                    b_mask = comp | 1
                    sum2 = 0
                    tmp2 = b_mask
                    while tmp2:
                        lsb = tmp2 & -tmp2
                        sh = lsb.bit_length() - 1
                        tmp2 ^= lsb
                        sum2 |= ((b_mask << sh) | (b_mask >> (p - sh))) & full_mask
                    if sum2 == full_mask:
                        if t > mx:
                            mx = t
                        break
                cur = nxt
        obs_list.append(mx)
    obs_max = np.array(obs_list)
    ax2.plot(ps, bounds_w4, 'o--', color=ORANGE, lw=1.2, ms=4.2,
             label=r'bound $3(\lfloor p/2\rfloor-4)+2$')
    ax2.plot(ps, obs_max, 's-', color=AQUA, lw=1.4, ms=4.5,
             label=r'observed max $j$')
    ax2.fill_between(ps, obs_max, bounds_w4, color='#fde7dc', alpha=0.45)
    ax2.text(24.4, 11.2, 'Sharp threshold:\n$p=11$ has $C_{11}^2$ per. $5$',
             ha='center', va='center', fontsize=5.4, color='#8c2d19',
             bbox=dict(boxstyle='round,pad=0.22', fc='#fff6f3', ec='#e6a593',
                       lw=0.6))
    ax2.set_title(r'C. Transient bound ($p\geq 13$)', fontsize=7.9,
                  fontweight='bold', color=NAVY, pad=4)
    ax2.set_xlim(11.8, 30.5)
    ax2.set_ylim(0, 35)
    ax2.set_xticks([13, 17, 19, 23, 29])
    ax2.set_yticks([0, 10, 20, 30])
    ax2.set_xlabel(r'prime order $p$', fontsize=7.4, labelpad=1)
    ax2.set_ylabel('steps $j$', fontsize=7.2, labelpad=2)
    ax2.tick_params(labelsize=6.8, pad=1.5)
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)
    ax2.grid(axis='y', color='#ebebeb', lw=0.5, zorder=0)
    ax2.legend(loc='upper left', frameon=False, fontsize=5.8,
               handletextpad=0.25, labelspacing=0.18, borderaxespad=0.1)

    fig.savefig(HERE / 'hero.png', dpi=300)


if __name__ == '__main__':
    main()
