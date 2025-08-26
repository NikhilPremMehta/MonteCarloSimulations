import random


deck = [0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1]

sum = 0

for i in range(1000000):
    random.shuffle(deck)
    for i in range(len(deck) - 1, -1, -1):
        if deck[i] == 1:
            sum += i + 1
            break

print(sum/1000000)