from sandwich_maker import SandwichMaker
from data import *
from cashier import Cashier

#Sandwich Maker Program
#A virtual sandwich vending machine that manages ingredients,
#processes coin payments, and prepares sandwiches of various sizes.

machine = SandwichMaker(resources)
cashier = Cashier()

is_on = True
while is_on:
    choice = input("What would you like? (small/ medium/ large/ off/ report): ").strip().lower()

    if choice == "off":
        print("Turning off the machine. Goodbye!")
        is_on = False

    elif choice == "report":
        print(f"Bread: {machine.machine_resources['bread']} slice(s)")
        print(f"Ham: {machine.machine_resources['ham']} slice(s)")
        print(f"Cheese: {machine.machine_resources['cheese']} ounce(s)")


    elif choice in recipes:
        recipe = recipes[choice]
        ingredients = recipe["ingredients"]
        cost = recipe["cost"]

        if machine.check_resources(ingredients):
            coins = cashier.process_coins()
            if cashier.transaction_result(coins, cost):
                machine.make_sandwich(choice, ingredients)

    else:
        print("Invalid option. Please choose small, medium, large, off, or report.")