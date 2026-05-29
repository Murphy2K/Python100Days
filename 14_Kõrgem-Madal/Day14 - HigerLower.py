logo = r"""
    __  ___       __             
   / / / (_)___ _/ /_  ___  _____
  / /_/ / / __ `/ __ \/ _ \/ ___/
 / __  / / /_/ / / / /  __/ /    
/_/ ///_/\__, /_/ /_/\___/_/     
   / /  /____/_      _____  _____
  / /   / __ \ | /| / / _ \/ ___/
 / /___/ /_/ / |/ |/ /  __/ /    
/_____/\____/|__/|__/\___/_/     
"""

vs = r"""
 _    __    
| |  / /____
| | / / ___/
| |/ (__  ) 
|___/____(_)
"""

print(logo)
from Day14_HigerLowerData import data
import random

def get_random_account(data):
    return random.choice(data)

score = 0
is_game_over = False
account_a = get_random_account(data)

while not is_game_over:

    account_b = get_random_account(data)
    while account_a == account_b:
        account_b = get_random_account(data)

    print("Kumb on suurema jälgijate arvuga? ")
    print(f"Vastus A: {account_a['name']} kes on {account_a['description']} ja pärit {account_a['country']}")
    print(vs)
    print(f"Vastus B: {account_b['name']} kes on {account_b['description']} ja pärit {account_b['country']}")

    followers_a = account_a['follower_count']
    followers_b = account_b['follower_count']
    if followers_a > followers_b:
        correct_answer = "a"
        print("a")
    else:
        correct_answer = "b"
        print("b")
    vastus = input("Kas A või B? ").lower().strip()
    if vastus == correct_answer:
        score += 1
        print(f"Õige! Praegune skoor: {score}")

        if correct_answer == 'b':
            account_a = account_b

    else:
        is_game_over = True
        print(f"Vale vastus. Lõppskoor: {score}")