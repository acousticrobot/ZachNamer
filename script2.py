import re
import random

adjs = []
verbs = []
nouns = []
preps = []

names = []

with open('wordsets/adjs.txt', 'r') as file:
    lines = []
    for line in file:
        adjs.append(line.strip())

with open('wordsets/verbs.txt', 'r') as file:
    lines = []
    for line in file:
        verbs.append(line.strip())

with open('wordsets/prep.txt', 'r') as file:
    lines = []
    for line in file:
        preps.append(line.strip())

with open('wordsets/nouns.txt', 'r') as file:
    lines = []
    for line in file:
        nouns.append(line.strip())

for num in range(1, 100):
    a = random.sample(adjs,1)
    n = random.sample(nouns,1)
    n2 = random.sample(nouns,1)
    v = random.sample(verbs,1)
    p = random.sample(preps,1)
    name = f"{a[0]} {n[0]} {v[0]} {p[0]} {a2[0]}"
    names.append(name)

with open('names.txt', 'a') as file:
    for name in names:
        file.write(name + '\n')
