import pytest
# from time import sleep: Commented out to shorten the test time.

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