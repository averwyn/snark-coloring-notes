"""Finite checks of both five-vertex paths and the switch in the even-tail proof."""
from itertools import product
from TailAudit import bits, q, image, out, Q


def path(contacts, edges):
    """Exact mixed path with fixed off-path bits and fixed internal edge bits."""
    left = q(contacts[0][0])
    for j, row in enumerate(contacts):
        if j == len(contacts)-1:
            return bool(left & Q & out(q(row[0]), q(row[1])))
        on_edge = out(left, q(row[-1])) & q(edges[j])
        left = image(on_edge) & Q


def possible(contacts):
    return any(path(contacts, edges) for edges in product(bits, repeat=len(contacts)-1))


def check():
    tested = 0
    for D, R in product(bits, repeat=2):
        assert path([(D, D), (R,), (D,), (1-R,), (D, D)], [1-D, 1-R, R, 1-D])
        tested += 1
    for V in bits:
        assert path([(1-V, 1-V), (V,), (V,), (V,), (1-V, 1-V)], [V, 1-V, 1-V, V])
        tested += 1
    print(tested, "five-vertex path checks passed.")
    n = 0
    pairs = list(product(bits, repeat=2))
    for D, a, b in product(bits, pairs, pairs):
        if (D, D) in (a, b) or (a[0] != a[1] and b[0] != b[1]):
            continue
        V = 1-D if a == b else D
        assert possible([a, (V,), b])
        allowed = [(1-V, 1-V)] if V != D else [(V, V), (V, 1-V), (1-V, V)]
        for pair in allowed:
            free = 1-V if pair[0] == pair[1] else V
            assert possible([(V, free), (1-D,), pair])
            n += 1
    print(n, "switch completions passed.")
    n = 0
    for V, exterior in product(bits, pairs):
        if exterior == (1-V, 1-V):
            continue
        x = V if exterior == (V, V) else 1-V
        assert possible([(x, x), (V,), exterior])
        n += 1
    print(n, "repeated-contact path checks passed.")


if __name__ == "__main__":
    check()
