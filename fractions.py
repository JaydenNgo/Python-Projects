
class Fraction():
    def __init__(self, numerator, denominator):
        if denominator == 0:
            self.num = None
            self.denom = None

        self.num = numerator
        self.denom = denominator

    def __str__(self):
        return f"{self.num}/{self.denom}"

    
    def __add__(self, other: Fraction):
        ad = self.num * other.denom
        bc = other.num * self.denom
        bd = self.denom * other.denom
        return Fraction(ad+bc, bd)

    def __radd__(self, other):
        if other == 0:
            return self
        return self.__add__(other)
    
    @property
    def decimal(self):
        return self.num / self.denom
    


a = Fraction(1,2)
b = Fraction(1,3)
c = Fraction(1,5)

alll = [a,b,c]
sums = sum(alll)
print(sums, sums.decimal)

def primes_up_to(n: int):
    l = [1] * n
    l[0] = l[1] = 0
    primes = []
    for i in range(n):
        if l[i]:  #if is prime
            primes.append(i)
            #clear all divisible by said prime
            for j in range(2*i,len(l),i):
                l[j] = 0
    return primes

primes = primes_up_to(100)
print(primes)
inverted_primes_floats = [1/i for i in primes]
inverted_primes_object = [Fraction(1,i) for i in primes]

subsum = sum(inverted_primes_object)
print(subsum)
print(subsum.decimal)

print(sum(inverted_primes_floats))