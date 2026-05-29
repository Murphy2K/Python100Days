MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
import os


def clear(): os.system('cls' if os.name == 'nt' else 'clear')  # Vabatahtlik, et ekraani puhastada


profit = 0
is_on = True


def is_resource_sufficient(ingredients):
    """Kontrollib ressursse ja tagastab False, kui midagi on puudu."""
    for item, amount in ingredients.items():
        if item == 'milk' and amount == 0: continue  # Skipib 0 piima
        if resources.get(item, 0) < amount:
            print(f"Vabandust, kohvimasinas ei ole piisavalt {item}.")
            return False
    return True


def process_coins():
    """Arvutab müntide väärtuse."""
    print("Palun sisesta mündid.")
    try:
        total = (int(input("Mitu veeranddollarist ($0.25)? ")) * 0.25) + \
                (int(input("Mitu kümnevõitu ($0.10)? ")) * 0.10) + \
                (int(input("Mitu viievõitu ($0.05)? ")) * 0.05) + \
                (int(input("Mitu sendist ($0.01)? ")) * 0.01)
        return total
    except ValueError:
        print("Vigane sisend. Raha tagastatud.")
        return 0


while is_on:
    choice = input("What would you like? (espresso/latte/cappuccino): ").lower()

    match choice:
        case "off":
            is_on = False

        case "report":
            print("\n--- VARUDE RAPORT ---")
            print(f"Vesi: {resources['water']}ml")
            print(f"Piim: {resources['milk']}ml")
            print(f"Kohv: {resources['coffee']}g")
            print(f"Raha: ${profit:.2f}\n")

        case "espresso" | "latte" | "cappuccino":
            drink = MENU[choice]

            if is_resource_sufficient(drink['ingredients']):
                money_received = process_coins()
                drink_cost = drink['cost']

                if money_received >= drink_cost:

                    # Tehingu edukas lõpuleviimine
                    change = round(money_received - drink_cost, 2)
                    if change > 0:
                        print(f"Siin on {change}€ vahetusraha.")

                    profit += drink_cost

                    # Varude lahutamine
                    for item, amount in drink['ingredients'].items():
                        resources[item] -= amount

                    print(f"\nSiin on teie {choice}. Nautige!\n")

                else:
                    print("Vabandust. Ei ole piisavalt raha. Raha tagastatud.\n")

        case _:
            print("Palun sisesta kehtiv valik.")