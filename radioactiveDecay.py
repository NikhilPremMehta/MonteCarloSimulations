import random
from math import exp
from time import time

import matplotlib.pyplot as plt
chance = 0.5
atomsNotDecayed = 1000000000
atomsDecayed = 0

print("Time | Num remaining")

def simulate_decay(atoms):
    # x_axis = [0]
    # y_axis = [atoms]
    time = 0
    while atoms > 0:
        for i in range(atoms):
            if random.random() > chance:
                atoms -= 1
        time += 1
        print(time, atoms)
        # x_axis.append(time)
        # y_axis.append(atomsNotDecayed)
    # plt.plot(x_axis, y_axis)
    # plt.xlabel('Time')
    # # naming the y axis
    # plt.ylabel('Atoms Remaining')
    #
    # # giving a title to my graph
    # plt.title('Atoms Remaining vs Time')
    #
    # # function to show the plot
    # plt.show()

def find_time_trend(num):
    num_atoms = []
    time_taken = []

    for i in range(num):
        start_atoms = 2**i
        num_atoms.append(start_atoms)
        init_time = time()
        simulate_decay(start_atoms)
        time_taken.append(time()-init_time)
        print(time_taken)
    print("\n\n")
    for j in num_atoms:
        print(j)
    print("\n\n")
    for j in time_taken:
        print(j)


#find_time_trend(32)

def compare_pred(start_atoms):
    predicted_time_poly = 3.45 + 1.78E-07 * start_atoms + 2.69E-16 * start_atoms ** 2
    predicted_time_exp = 71.2*exp(1.48E-09*start_atoms)
    predicted_time_lin = 4.15E-07*start_atoms + 0.0345 #This one ignores the last point

    init_time = time()
    simulate_decay(start_atoms)
    print(f"Real Time: {time() - init_time}, Predicted Time: {predicted_time_lin}\nError Percent: {100*(predicted_time_lin/(time() - init_time)-1)}%")


compare_pred(2**31-1)