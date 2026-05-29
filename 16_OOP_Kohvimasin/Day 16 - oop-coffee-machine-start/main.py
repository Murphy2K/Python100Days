from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

#Loo objektid
menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

is_on = True

while is_on:
    # 1. Küsi kasutajalt, mida ta soovib
    valikud = menu.get_items()  # See meetod tagastab joogid nagu "latte/espresso/cappuccino"
    valik = input(f"Mida soovid? ({valikud}): ").lower()

    if valik == "off":
        is_on = False
    elif valik == "report":
        # 2. Näita masina seisundit (ressursid ja raha)
        coffee_maker.report()
        money_machine.report()
    else:
        # 3. Otsi jook menüüst
        jook = menu.find_drink(valik)

        # Kui jook on olemas JA ressursse jagub
        if jook is not None and coffee_maker.is_resource_sufficient(jook):
            # Küsi raha ja kontrolli, kas makse õnnestus
            if money_machine.make_payment(jook.cost):
                # Tee kohvi
                coffee_maker.make_coffee(jook)
