import itertools
def timsohoanvi(N):
    s=list(str(N))
    permutations=sorted(set(itertools.permutations(s)))
    for i in permutations:
        so=int(''.join(i))
        if so>N:
            return so
    return 'F'
fi=open('HVSO.inp')
n=int(fi.readline())
fi.close()
print(timsohoanvi(n))
