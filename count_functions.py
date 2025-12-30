# Ver. 1.0 Features
from time import sleep
# Ver. 1.1 Features
from random import randint

# Ver. 1.0 Features
def count_time_and_growth():
    growth_level = range(10)
    print("You've summoned a dot size dog.")
    for i in growth_level: #This block should repeat 10 times.
        sleep(60) #In 60 sec, the print() following executes.
        print(f"Your dot dog has become {i+1} year old.") #i+1 to start the level at 1, because range() starts at 0.
    else:
        print("Your dot dog has stopped growing.")

# Ver. 1.1 Features
def digital_pet_actions():
    digital_pet_actions_list = [
        "is barking.", "is jumping.", "is sniffing.",
        "is smiling.", "is staring at you.", "is hungry.",
        "has found a mouse.", "is coding.", "is reading.",
        "wants to sleep.", "is sleeping.", "is rebooting."
    ]
    while digital_pet_actions_list != []:
        random_list_index = randint(0, len(digital_pet_actions_list)-1)
        print(f"Your dot dog {digital_pet_actions_list[random_list_index]}")
        digital_pet_actions_list.pop(random_list_index)
        sleep(60)