import random
import math

def funct(x):
    #sin(x) + 1
    return math.sin(x) + 1

start_bound_x, end_bound_x, start_bound_y, end_bound_y = -2,2,0,2

num = 1000 #num trials
equation = funct
real_area = 4 #actual area - used for percent error calc


def find_area(num):
    count = 0 #counter of random values inside the graph
    for i in range(1,num+1):
        rand_x = random.random() * (end_bound_x-start_bound_x) + start_bound_x
        rand_y = random.random() * (end_bound_y-start_bound_y) + start_bound_y
        if rand_y <= equation(rand_x):
            count += 1
        calculated_area = (count/i) * (end_bound_x-start_bound_x) * (end_bound_y-start_bound_y)
        print(calculated_area)
        # percent_error = 100*(calculated_area - real_area)/real_area
        # print(percent_error)
    return (count/num) * (end_bound_x-start_bound_x) * (end_bound_y-start_bound_y) #Proportion * rectangle area


print(find_area(num))