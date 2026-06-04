def div_sieve(lim):
    d = [0] * (lim + 1)
    for i in range(1, int(lim**0.5) + 1):
        d[i * i] += 1
        for j in range(i + 1, lim // i + 1):
            d[i * j] += 2
    return d
print(div_sieve(8))
