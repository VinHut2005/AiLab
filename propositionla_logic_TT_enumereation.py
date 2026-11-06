
from itertools import product

def implies(a, b):
    return not a or b

print("P\tQ\tR\tP->Q\tQ->R\tKB\tQuery")
print("-" * 55)

entails = True

for P, Q, R in product([True, False], repeat=3):

    a = implies(P, Q)
    b = implies(Q, R)

    KB = a and b
    query = implies(P, R)

    print(
        ('T' if P else 'F'), "\t",
        ('T' if Q else 'F'), "\t",
        ('T' if R else 'F'), "\t",
        ('T' if a else 'F'), "\t",
        ('T' if b else 'F'), "\t",
        ('T' if KB else 'F'), "\t",
        ('T' if query else 'F')
    )

    if KB and not query:
        entails = False

print("-" * 55)
print("KB entails Query:", entails)
