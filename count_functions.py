
from time import sleep

# Ver. 1.0 Features
def count_time_and_growth():
    growth_level = range(10)
    print("You've summoned a dot size dog.")
    for i in growth_level: #This block should repeat 10 times.
        sleep(60) #In 60 sec, the print() following executes.
        print(f"Your dot dog has become {i+1} year old.") #i+1 to start the level at 1, because range() starts at 0.
    else:
        print("Your dot dog has stopped growing.")