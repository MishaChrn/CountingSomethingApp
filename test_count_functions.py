import pytest
# from time import sleep: Commented out to shorten the test time.
from random import randint # Ver. 1.1 Features

# Ver. 1.0 Features
def test_count_time_and_growth():
    growth_level = range(10)
    print("You've summoned a dot size dog.")
    for i in growth_level:
        # sleep(60): Commented out to shorten the test time.
        print(f"Your dot dog has become {i+1} year old.")
    else:
        print("Your dot dog has stopped growing.")
    assert 0 < i+1 < 11

# Ver. 1.1 Features
def test_digital_pet_actions():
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
        # sleep(60): Commented out to shorten the test time.
        # 60秒待つ前にif文でリストが空かどうか調べて、空ならループをbreakしたい
        # 重複する要素を表示しないことを確認したいので、テスト用に、popした要素のみ含むlist
        # と呼び出した要素がイコールでないことを調べる関数ほしいかも
    assert digital_pet_actions_list == []

