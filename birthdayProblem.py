from datetime import date
import random
import matplotlib.pyplot as plt

random.seed(100)

#Finds number of shared birthdays given a number of people
def num_shared_birthdays(num_people):
    #List of peoples birthdays
    birthday_list = []

    for i in range(num_people):
        #Random number from  1-365 for each day - converting it to a date is unneccesary
        rand_date = date.fromordinal(random.randint(1,365))
        birthday_list.append(rand_date)

    #Finds number of shared birthday by seeing the number of duplicate values
    dup_birthdays = len(birthday_list) - len(set(birthday_list))

    return dup_birthdays

#Runs num_shared_birthdays multiple times
def sim_mult_trials(num_people, num_trials,show_graph):
    count = 0
    ratios = [] #Used for the graph

    for i in range(1,num_trials+1):
        count += 1 if num_shared_birthdays(num_people) > 0 else 0 #increases count if any duplicates
        ratios.append(count/i)

    #Creates the graph
    if show_graph:
        plt.plot(ratios)
        plt.show()

    return count/num_trials

#Finds correlation between number of people and fraction of times a duplicate birthday is found
def find_correlation(max_people,step,num_trials):

    #X and Y values for graphs correspondingly
    people = []
    ratios = []

    for i in range(0,max_people,step):
        people.append(i)
        ratios.append(sim_mult_trials(i,num_trials,False))

    #Creates graph
    plt.plot(people,ratios)
    plt.show()

#print(num_shared_birthdays(23))
#print(sim_mult_trials(23, 10000,True))
find_correlation(70,1,10000)
