import random
import matplotlib.pyplot as plt

random.seed(322)

def run_sim(num, switch):
    #Win count
    wins = 0

    #List of win ratios to plot
    ratios = []

    for i in range(1,num+1):
        #Pick random winning door and random chosen door
        win = random.randint(1,3)
        rand_pick = random.randint(1,3)

        #Choices of which doors to reveal
        reveal_choices = [1,2,3]
        if win in reveal_choices:
            reveal_choices.remove(win)
        if rand_pick in reveal_choices:
            reveal_choices.remove(rand_pick)

        #Reveal door
        shown = random.sample(reveal_choices,1)[0]

        #Find possible door that can be switched to
        re_pick = [1,2,3]
        re_pick.remove(shown)
        re_pick.remove(rand_pick)

        #Switch if enabled in method header
        if switch:
            rand_pick = re_pick[0]

        #If picked the winning, increment counter
        if rand_pick == win:
            wins += 1
        ratios.append(wins/i)

    plt.plot(ratios)
    plt.show()

    return wins/num

print(run_sim(1000,True))





