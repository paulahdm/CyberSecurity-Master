from math import sqrt

def fermat_factorization(n):
    t = int(sqrt(n)) + 1
    while sqrt(t*t - n) != int(sqrt(t*t - n)):
        print(t*t - n)
        t += 1
    return t, sqrt(t*t - n)