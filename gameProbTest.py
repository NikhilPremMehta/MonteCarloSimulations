import random

activation_chance = 0.5
num_activations = 0
skip = False
num_turns = 1000000

for i in range(num_turns):
    if skip:
        skip = False
    elif random.random() < activation_chance:
        num_activations += 1
        skip = True
print(num_activations/num_turns)