# SPDX-License-Identifier: MIT
"""Check the four layouts at the end of TwoShared.md."""
from LocalWords import Diagram, bits


def main():
    n = 0
    for g in 'vm':
        pair = 'vmn'.replace(g, '')
        for adjacent in ('bb', 'bc'):
            branches = 'cc' if adjacent == 'bb' else 'bc'
            edges = 'xp xu ua uv pb pc am an hv hm hn '
            edges += ' '.join(a + b for a, b in zip(pair, adjacent))
            local = Diagram(edges, 'x' + g + branches)
            good = set()
            for b, sums in local.solutions(mixed='x' + g):
                if all(abs(sums[v]) == 3 for v in branches):
                    good.add(b[local.end:])
            for t, k, r in bits(3):
                need = (t, k, r, r if branches == 'cc' else -r)
                assert need in good, (g, adjacent, need)
                n += 1
    assert n == 32
    print('Two shared parts: 4 diagrams,', n, 'signed boundary cases passed.')


if __name__ == '__main__':
    main()
