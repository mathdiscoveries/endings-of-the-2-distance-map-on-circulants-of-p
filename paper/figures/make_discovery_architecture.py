"""Discovery and proof architecture for prime-order circulant endings.

Standalone 300-DPI 4-column schematic with zero crossing arrows.
"""

# Standard Library
from pathlib import Path

# Third Party
import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

HERE = Path(__file__).resolve().parent
BLUE, ORANGE, AQUA, INK = '#257de0', '#e6611c', '#009e73', '#1e1e1e'
FILL = {'compute': '#e3effc', 'proof': '#fde7dc', 'lean': '#d9f3ec'}
EDGE = {'compute': BLUE, 'proof': ORANGE, 'lean': AQUA}

BOXES = {
    'scan': (
        0.004, 0.54, 0.214, 0.41, 'compute', 'Exhaustive orbit scan',
        '19,264 valid prime circulants\n($13\\leq p\\leq 29$); motivates proof\n(3-basin split & slack $\\geq 2$)'
    ),
    'weight': (
        0.004, 0.05, 0.214, 0.41, 'proof', 'Weight monotonicity',
        '$w(S)=\\min(|S|,|S^*|)$;\nKneser on $\\mathbb{Z}/p\\mathbb{Z}$ $\\Rightarrow$\n$w(D(S))\\geq w(S)$'
    ),
    'ties': (
        0.254, 0.54, 0.242, 0.41, 'proof', 'No consecutive\nnon-covering ties',
        'two ties ($w>2$, neither $S$\nnor $D(S)$ covers) $\\Rightarrow$\ncentered $d[-u,u]$, contra $p\\geq 13$'
    ),
    'bound': (
        0.254, 0.05, 0.242, 0.41, 'proof', '3-step advance & basins',
        'for $w>2$, within $\\leq 3$ steps:\n$w$ rises or hits mutual pair;\n$w=0,2$ give empty & cycle'
    ),
    'theorems': (
        0.524, 0.54, 0.214, 0.41, 'proof', 'Theorems 1\u20133 ($p\\geq 13$)',
        'trichotomy, transient bound\n$3(\\lfloor p/2\\rfloor-w)+2$, and\nexact count $p-1$'
    ),
    'except': (
        0.524, 0.05, 0.214, 0.41, 'proof', 'Theorem 4 ($p=11$)',
        '$C_{11}^2=\\mathrm{Cay}(\\mathbb{Z}_{11},\\{\\pm 1,\\pm 2\\})$\nperiod $5$ (Lean); diam $3$ (BFS)\n(shared sharpness witness)'
    ),
    'lean': (
        0.766, 0.54, 0.230, 0.41, 'lean', 'Lean 4 + Mathlib',
        '4/4 main theorems compared;\n252 audited declarations,\n0 sorry, standard axioms'
    ),
    'checks': (
        0.766, 0.05, 0.230, 0.41, 'lean', 'Independent checks',
        '29 Lean sanity entries;\nBFS ($13\\leq p\\leq 23$, 2,880),\nbitmask ($13\\leq p\\leq 29$)'
    ),
}

ARROWS = [
    ('scan', 'ties'),
    ('weight', 'ties'),
    ('ties', 'bound'),
    ('bound', 'theorems'),
    ('except', 'theorems'),
    ('theorems', 'lean'),
    ('theorems', 'checks'),
    ('lean', 'checks'),
]


def anchor(key, side):
    x, y, w, h = BOXES[key][:4]
    return {
        'l': (x, y + h / 2),
        'r': (x + w, y + h / 2),
        't': (x + w / 2, y + h),
        'b': (x + w / 2, y),
    }[side]


def sides(a, b):
    ax, ay, aw, ah = BOXES[a][:4]
    bx, by, bw, bh = BOXES[b][:4]
    if abs(ax - bx) < 1e-9:
        return ('b', 't') if ay > by else ('t', 'b')
    return ('r', 'l') if ax < bx else ('l', 'r')


def main():
    plt.rcParams.update({'font.size': 8, 'font.family': 'DejaVu Sans'})
    fig, ax = plt.subplots(figsize=(7.0, 2.35), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    for key, (x, y, w, h, kind, title, body) in BOXES.items():
        ax.add_patch(FancyBboxPatch(
            (x, y), w, h,
            boxstyle='round,pad=0,rounding_size=0.02',
            fc=FILL[kind], ec=EDGE[kind], lw=1.0,
        ))
        multiline_t = '\n' in title
        ax.text(x + w / 2, y + h - 0.032, title, ha='center', va='top',
                fontsize=6.8 if multiline_t else 7.2, fontweight='bold',
                color=INK, linespacing=1.08)
        ax.text(x + w / 2, y + h * (0.31 if multiline_t else 0.37), body,
                ha='center', va='center',
                fontsize=6.4, color=INK, linespacing=1.22)
    for a, b in ARROWS:
        sa, sb = sides(a, b)
        is_dashed = a in ('scan', 'except')
        p1, p2 = anchor(a, sa), anchor(b, sb)
        ax.add_patch(FancyArrowPatch(
            p1, p2,
            arrowstyle='-|>', mutation_scale=8,
            color='#666666' if is_dashed else '#555555',
            lw=0.9, ls='--' if is_dashed else '-', shrinkA=1, shrinkB=1,
        ))
        if a == 'except':
            ax.text(
                p1[0] - 0.012, (p1[1] + p2[1]) / 2, 'sharpness context',
                ha='right', va='center', fontsize=5.6,
                style='italic', color='#555555',
            )
    fig.subplots_adjust(left=0.005, right=0.995, top=0.99, bottom=0.01)
    fig.savefig(HERE / 'discovery_architecture.png', dpi=300)


if __name__ == '__main__':
    main()
