"""Check the two branch layouts in BranchDefect.md, using signs."""
from itertools import product

S = (-1, 1)


def signs(n):
    return product(S, repeat=n)


def path(*rows, edges=None):
    n = len(rows)
    for k, row in enumerate(rows):
        assert len(row) == 1 + (k in (0, n-1))
    for seq in signs(n-1) if edges is None else (edges,):
        assert len(seq) == n-1
        sums = [sum(row) + sum(seq[max(0,k-1):k+1]) for k, row in enumerate(rows)]
        if all(abs(a) == 1 for a in sums) and all(
                a != b for a, b in zip(sums, sums[1:])):
            return True
    return False


def check_branch():
    count = 0
    for b,c,y,w in signs(4):
        t = -y
        P = -t*b*c
        assert len(set((y,w,t))) > 1
        assert path((P,t),(b,c))
        count += 1
    print(count, "parallel branch signs passed.")
    count = 0
    for b,t in signs(2):
        assert path((t,t),(b,),(t,),(-b,),(t,t), edges=(-t,-b,b,-t))
        assert path((t,b),(-b,),(-t,b))
        count += 2
    print(count, "crossed branch signs and return to the original orientation passed.")
    count = 0
    for P,Z,third in signs(3):
        # Multiply the three-contact probability by 24.
        assert 3 - (-P*P + P*Z*third - P*Z*third) == 4
        count += 1
    print(count, "equal-input three-contact weights passed.")


def check_defect():
    count = 0
    for z,k,a,b,J,d in signs(6):
        Z, N = z*k, a*b
        V = -Z*J
        assert path((z,k),(V,J))
        assert path((a,b),(d,-d*N))
        count += 1
    print(count, "same-end defect reversals passed.")
    count = 0
    for delta,J in signs(2):
        E = delta*J
        assert path((E,E),(-E,),(-J,J))
        count += 1
    for a,b,r,s,J,d in signs(6):
        M, N = a*b, r*s
        U = -M*J
        assert path((a,b),(U,J))
        assert path((r,s),(d,-d*N))
        assert len(set((-1,1,U))) > 1
        count += 1
    for delta,J in signs(2):
        old = -delta*J
        assert path((-old,-old),(-old,),(-old,-old))
        assert path((-old,-old),(old,),(-1,1))
        count += 2
    print(count, "opposite-end defect switches passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    check_branch()
    check_defect()
    for j,z in signs(2):
        assert path((z,-z),(-j,),(j,j),edges=(j,-j))
    for b,c in signs(2):
        assert path((-b,-b),(b,),(c,),(c,b),edges=(b,-b,-c))
    print("8 additional path assignments passed.")
