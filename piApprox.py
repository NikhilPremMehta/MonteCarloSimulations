import math
import random
from math import hypot

def find_pi_circle(num_points):
    inside_circle_count = 0
    for i in range(1,num_points+1):
        random_x = random.random() * 2 -1
        random_y = random.random() * 2 -1
        if(hypot(random_x,random_y) <= 1):
            inside_circle_count += 1
        if i % 10 == 0:
            cur_ratio = inside_circle_count/i
            cur_estimated_pi = cur_ratio * 4
            estimate_error = 100*(cur_estimated_pi - math.pi)/(math.pi)
            # print(f"Pi Estimate at {i} points: {cur_estimated_pi}")
            # print(cur_estimated_pi)
            print(estimate_error)
    ratio = inside_circle_count/num_points
    pi = ratio * 4
    return pi

def find_pi_oval(num_points, width, height):
    inside_oval_count = 0
    for i in range(1,num_points+1):
        random_x = random.random() * width - width/2
        random_y = random.random() * height - height/2
        if ((random_x**2)/(width/2)**2 + (random_y**2)/(height/2)**2 <= 1):
            inside_oval_count += 1
        if i % 10 == 0:
            cur_ratio = inside_oval_count/i
            cur_estimated_pi = cur_ratio * 4
            # print(f"Pi Estimate at {i} points: {cur_estimated_pi}")
            print(cur_estimated_pi)
    ratio = inside_oval_count/num_points
    pi = ratio * 4
    return pi

find_pi_circle(1000000)
#print(find_pi_oval(10000000,4,5))


