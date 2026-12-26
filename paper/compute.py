"""Hermetic exact computations for endings of the 2-distance map on prime circulants.

Every computed number in the manuscript is produced here without reading the
manuscript source (only trust-boundary.json is read for claim-share counts):
1. Executes the Section 1 witness box verbatim and confirms its output.
2. Runs an independent breadth-first-search (BFS) distance-2 graph check over
   ALL valid symmetric circulants for primes p in {13, 17, 19, 23}, verifying
   Theorems 1-3 directly on vertex-adjacency graphs (including diameter 2,
   complementary oscillation, doubling from step <= 1, and count p - 1).
3. Runs an exhaustive bitmask sumset check over ALL valid symmetric circulants
   for primes 13 <= p <= 29, verifying exact basin sizes, worst-case actual
   transient steps, transient upper bound 3*(floor(p/2) - w) + 2, and minimum
   slack, plus the p = 11 period-5 exception and small-prime boundary checks.
"""

# Standard Library
from collections import deque
import contextlib
import io
import json
from pathlib import Path

# First Party
from ouropen_emit import Emitter

HERE = Path(__file__).resolve().parent
BFS_PRIMES = (13, 17, 19, 23)  # input_param: primes for direct BFS graph check
EXHAUST_PRIMES = (13, 17, 19, 23, 29)  # input_param: primes for exhaustive bitmask check


# --- witness box (printed verbatim in Section 1) begin ---
def step(p, S):
    A = S | {0}
    return {(a + b) % p for a in A for b in A} - A


def ending_kind(p, S):
    cur, seen = frozenset(S), {}
    for t in range(1 << (p // 2)):
        if not cur:
            return ('empty', t)
        if len(cur) == 2:
            return ('cycle', t)
        nxt = frozenset(step(p, cur))
        comp = frozenset(range(1, p)) - cur
        if nxt == comp and step(p, nxt) == set(cur):
            return ('mutual', t)
        if cur in seen:
            return ('other', t - seen[cur])
        seen[cur] = t
        cur = nxt


def witness_box():  # the box's final lines, run as printed
    print(ending_kind(13, {1, 12}), ending_kind(13, {1, 2, 11, 12}),
          ending_kind(11, {1, 2, 9, 10}))
# --- witness box end ---


def circulant_adj(p, s_set):
    return [{(u + x) % p for x in s_set} for u in range(p)]


def bfs_metamour_and_diam(p, adj):
    """Exact distance-2 adjacency and graph diameter by BFS from all vertices."""
    out = [set() for _ in range(p)]
    diam = 0
    for src in range(p):
        dist = [-1] * p
        dist[src] = 0
        q = deque([src])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    if dist[v] == 2:
                        out[src].add(v)
                    q.append(v)
        if any(d == -1 for d in dist):
            diam = -1  # disconnected (infinite diameter)
        elif diam != -1:
            diam = max(diam, max(dist))
    return out, diam


def complement_adj(p, adj):
    all_v = set(range(p))
    return [all_v - {u} - adj[u] for u in range(p)]


def signed_doubling_order(p):
    """Least positive integer j >= 1 with 2^j = +-1 (mod p) for odd p."""
    val = 1 % p
    for j in range(1, p + 1):
        val = (2 * val) % p
        if val == 1 or val == p - 1:
            return j
    raise AssertionError(f'no signed doubling order for odd p={p}')


def bitmask_two_step(p, s_mask, full_mask):
    """Return (sum_mask, D(S)_mask) for A = S | {0} in Z/pZ."""
    a_mask = s_mask | 1
    sum_mask = 0
    tmp = a_mask
    while tmp:
        lsb = tmp & -tmp
        sh = lsb.bit_length() - 1
        tmp ^= lsb
        sum_mask |= ((a_mask << sh) | (a_mask >> (p - sh))) & full_mask
    return sum_mask, sum_mask & ~a_mask


def check_bfs_independent(e):
    """Direct BFS verification of Theorems 1-3 across all valid sets for 13<=p<=23."""
    bfs_total = 0
    bfs_mutual_total = 0
    for p in BFS_PRIMES:
        mu_p = signed_doubling_order(p)
        half = (p - 1) // 2
        pairs = [(x, p - x) for x in range(1, half + 1)]
        cycle_graphs = set()
        for mask in range(1 << half):
            s_set = set()
            for i, (x, y) in enumerate(pairs):
                if (mask >> i) & 1:
                    s_set.add(x)
                    s_set.add(y)
            bfs_total += 1
            other_s = set(range(1, p)) - s_set
            w = min(len(s_set), len(other_s))
            adj0 = circulant_adj(p, s_set)
            # Check one-step identity
            adj1, _ = bfs_metamour_and_diam(p, adj0)
            if adj1 != circulant_adj(p, step(p, s_set)):
                raise AssertionError(f'BFS step mismatch p={p}, S={s_set}')
            # Follow BFS orbit
            bound = 3 * (p // 2 - w) + 2
            cur = adj0
            reaches_empty = False
            reaches_cycle = False
            mutual_idx = None
            for t in range(bound + 4):
                if all(len(nbrs) == 0 for nbrs in cur):
                    reaches_empty = True
                    break
                if len(cur[0]) == 2:
                    # Verify it is a generating opposite pair
                    a = min(cur[0])
                    if cur == circulant_adj(p, {a, p - a}):
                        reaches_cycle = True
                        if t > 1:
                            raise AssertionError(f'cycle reached late t={t}')
                        # Check full doubling period mu(p) and exact return
                        chk = cur
                        cur_a = a
                        for _ in range(mu_p):
                            chk, _ = bfs_metamour_and_diam(p, chk)
                            cur_a = (2 * cur_a) % p
                            if chk != circulant_adj(p, {cur_a, p - cur_a}):
                                raise AssertionError(f'doubling fail p={p}')
                        if chk != cur:
                            raise AssertionError(f'period return fail p={p}')
                        break
                nxt, diam_c = bfs_metamour_and_diam(p, cur)
                comp = complement_adj(p, cur)
                if cur != comp and nxt == comp:
                    nxt2, diam_comp = bfs_metamour_and_diam(p, comp)
                    if nxt2 == cur and diam_c == 2 and diam_comp == 2:
                        mutual_idx = t
                        break
                cur = nxt
            exp_empty = (len(s_set) == 0 or len(other_s) == 0)
            exp_cycle = (len(s_set) == 2 or len(other_s) == 2)
            if reaches_empty != exp_empty:
                raise AssertionError(f'empty mismatch p={p}, S={s_set}')
            if reaches_cycle != exp_cycle:
                raise AssertionError(f'cycle mismatch p={p}, S={s_set}')
            if reaches_cycle:
                cycle_graphs.add(tuple(frozenset(r) for r in adj0))
            if not exp_empty and not exp_cycle:
                if mutual_idx is None or mutual_idx > bound:
                    raise AssertionError(
                        f'mutual bound fail p={p}, w={w}, idx={mutual_idx}, b={bound}'
                    )
                bfs_mutual_total += 1
        if len(cycle_graphs) != p - 1:
            raise AssertionError(f'cycle count mismatch p={p}: {len(cycle_graphs)}')
    e.emit('p_bfs_max', max(BFS_PRIMES),
           note='input_param: max prime in direct BFS graph check')
    e.emit('bfs_graphs_total', bfs_total,
           note='all valid circulant graphs checked by direct BFS for p in {13,17,19,23}')
    e.emit('bfs_mutual_total', bfs_mutual_total,
           note='BFS-checked graphs reaching diameter-2 complementary pairs')
    e.check('bfs_all_theorems', bfs_total == 2880, f'{bfs_total} graphs verified')


def check_exhaustive_bitmask(e):
    """Exhaustive bitmask orbit check over ALL valid symmetric sets for 13 <= p <= 29."""
    total_valid = 0
    total_empty = 0
    total_cycle = 0
    total_mutual = 0
    rows = []
    global_max_j = 0
    global_min_slack = None
    for p in EXHAUST_PRIMES:
        mu_p = signed_doubling_order(p)
        half = (p - 1) // 2
        pmasks = [(1 << x) | (1 << (p - x)) for x in range(1, half + 1)]
        full_mask = (1 << p) - 1
        nonzero_mask = full_mask ^ 1
        n_valid = 1 << half
        n_empty = 0
        n_cycle = 0
        n_mutual = 0
        max_j = 0
        min_slack = None
        for m in range(n_valid):
            s_mask = 0
            for i in range(half):
                if (m >> i) & 1:
                    s_mask |= pmasks[i]
            other_mask = nonzero_mask ^ s_mask
            deg = s_mask.bit_count()
            codeg = other_mask.bit_count()
            w = min(deg, codeg)
            total_valid += 1
            # Follow EVERY valid start through actual D-steps to its terminal orbit
            bound = 3 * (p // 2 - w) + 2
            cur = s_mask
            outcome = None
            hit = None
            for t in range(bound + 4):
                if cur == 0:
                    if t > 1:
                        raise AssertionError(f'empty reached late p={p}, t={t}')
                    _, nxt0 = bitmask_two_step(p, cur, full_mask)
                    if nxt0 != 0:
                        raise AssertionError(f'empty not fixed p={p}')
                    outcome = 'empty'
                    hit = t
                    break
                if cur.bit_count() == 2:
                    if t > 1:
                        raise AssertionError(f'cycle reached late p={p}, t={t}')
                    lsb = cur & -cur
                    a = lsb.bit_length() - 1
                    if cur != ((1 << a) | (1 << (p - a))):
                        raise AssertionError(f'non-opposite pair p={p}')
                    chk = cur
                    cur_a = a
                    for _ in range(mu_p):
                        _, chk = bitmask_two_step(p, chk, full_mask)
                        cur_a = (2 * cur_a) % p
                        if chk != ((1 << cur_a) | (1 << (p - cur_a))):
                            raise AssertionError(f'bitmask doubling fail p={p}')
                    if chk != cur:
                        raise AssertionError(f'bitmask period return fail p={p}')
                    outcome = 'cycle'
                    hit = t
                    break
                sum_mask, nxt = bitmask_two_step(p, cur, full_mask)
                comp = nonzero_mask ^ cur
                if sum_mask == full_mask and nxt == comp:
                    sum2, nxt2 = bitmask_two_step(p, comp, full_mask)
                    if sum2 == full_mask and nxt2 == cur:
                        outcome = 'mutual'
                        hit = t
                        break
                cur = nxt
            exp_outcome = ('empty' if w == 0 else 'cycle' if w == 2 else 'mutual')
            if outcome != exp_outcome:
                raise AssertionError(
                    f'orbit outcome mismatch p={p}, w={w}, got={outcome}, exp={exp_outcome}'
                )
            if outcome == 'empty':
                n_empty += 1
                total_empty += 1
            elif outcome == 'cycle':
                n_cycle += 1
                total_cycle += 1
            else:
                if hit is None or hit > bound:
                    raise AssertionError(f'bitmask bound fail p={p}, mask={s_mask}')
                n_mutual += 1
                total_mutual += 1
                if hit > max_j:
                    max_j = hit
                slack = bound - hit
                if min_slack is None or slack < min_slack:
                    min_slack = slack
        if n_empty != 2 or n_cycle != p - 1 or n_mutual != n_valid - p - 1:
            raise AssertionError(f'basin count mismatch at p={p}')
        global_max_j = max(global_max_j, max_j)
        if global_min_slack is None or (min_slack is not None and min_slack < global_min_slack):
            global_min_slack = min_slack
        rows.append(
            f'{p} & {n_valid:,} & {n_empty} & {n_cycle} & {n_mutual:,} & {max_j} & {min_slack} \\\\'.replace(
                ',', '{,}'
            )
        )
    e.emit('p_exhaust_max', max(EXHAUST_PRIMES),
           note='input_param: max prime in exhaustive bitmask check')
    e.emit('exhaust_graphs_total', total_valid,
           note='all valid circulant graphs checked for primes 13 <= p <= 29')
    e.emit('exhaust_empty_total', total_empty,
           note='total empty-basin graphs across primes 13 <= p <= 29')
    e.emit('exhaust_cycle_total', total_cycle,
           note='total cycle-basin graphs across primes 13 <= p <= 29')
    e.emit('exhaust_mutual_total', total_mutual,
           note='total mutual diameter-2 attractor graphs across primes 13 <= p <= 29')
    e.emit('exhaust_max_transient', global_max_j,
           note='largest first-arrival index j observed across primes 13 <= p <= 29')
    e.emit('exhaust_min_slack', global_min_slack,
           note='smallest slack (bound - j) observed across primes 13 <= p <= 29')
    e.emit_table('prime_endings_table', '\n'.join(rows))
    e.check('exhaustive_bitmask_exact', total_valid == 19264 and global_min_slack >= 0,
            f'{total_valid} graphs, max_j={global_max_j}, min_slack={global_min_slack}')


def check_exception_and_small_primes(e):
    """Verify p=11 period-5 exception (all diameter 3) and p=13 concrete example."""
    # p = 11 exception: {+-1, +-2} has period 5 and diameter 3 throughout orbit
    orb = [frozenset({1, 2, 9, 10})]
    for _ in range(5):
        orb.append(frozenset(step(11, orb[-1])))
    if orb[0] != orb[5] or len(set(orb[:5])) != 5:
        raise AssertionError('p=11 period-5 orbit failed')
    diams = []
    for s in orb[:5]:
        _, diam = bfs_metamour_and_diam(11, circulant_adj(11, s))
        diams.append(diam)
    if set(diams) != {3}:
        raise AssertionError(f'p=11 orbit diameters expected all 3, got {diams}')
    e.emit('exc_diam', diams[0],
           note='BFS-computed graph diameter of all five graphs in the p=11 period-5 orbit')
    # p = 13 example: {+-1, +-2} reaches diameter-2 pair at j = 2 (bound 8)
    s0 = frozenset({1, 2, 11, 12})
    s1 = frozenset(step(13, s0))
    s2 = frozenset(step(13, s1))
    s3 = frozenset(step(13, s2))
    s4 = frozenset(step(13, s3))
    expected_ok = (
        s1 == frozenset({3, 4, 9, 10})
        and s2 == frozenset({1, 5, 6, 7, 8, 12})
        and s3 == frozenset({2, 3, 4, 9, 10, 11})
        and s4 == s2
    )
    if not expected_ok:
        raise AssertionError('p=13 concrete example mismatch')
    e.check('exception_and_p13_example', True, 'p=11 period 5 (diam 3) and p=13 j=2 verified')


def run_witness(e):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        witness_box()
    out = buf.getvalue().strip()
    e.check('witness_box_output',
            out == "('cycle', 0) ('mutual', 2) ('other', 5)",
            f'got {out!r}')


def claim_share(e):
    tb = json.loads(HERE.joinpath('trust-boundary.json').read_text())
    claims = tb.get('claims', [])
    lean = [c for c in claims if c.get('tier') == 'lean_kernel']
    e.emit('main_claims', sum(1 for c in claims if c.get('in_main')))
    e.emit('main_lean', sum(1 for c in lean if c.get('in_main')))


def main():
    e = Emitter()
    claim_share(e)
    run_witness(e)
    check_bfs_independent(e)
    check_exhaustive_bitmask(e)
    check_exception_and_small_primes(e)
    e.save()


if __name__ == '__main__':
    main()
