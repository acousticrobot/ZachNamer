import re
import random


adj = []
noun = []
names = []

with open('_adj.txt', 'r') as file:
    lines = []
    for line in file:
        lines.append(line.strip())
        adj.extend(line.split(" "))

with open('_nouns.txt', 'r') as file:
    lines = []
    for line in file:
        lines.append(line.strip())
        noun.extend(line.split(" "))

for num in range(1, 100):
    a = random.sample(adj,1)
    n = random.sample(noun,1)
    name = " ".join([a[0], n[0]])
    names.append(name)

with open('names.txt', 'a') as file:
    for name in names:
        file.write(name + '\n')
