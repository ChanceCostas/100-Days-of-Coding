
is_off = input("At this time you can turn off the coffee machine by typing 'off' or type 'ok' to run the program: ")
g = input("\nType 'report' to see the ingredients or 'restore' to refill them: ")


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

while is_off == "ok":


    if g == "restore":
        resources["water"] += 300
        resources["milk"] += 200
        resources["coffee"] += 100

        print("The coffee machine has been restored!")

    elif g == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")

    elif g == "off":
        print("Turning off the coffee machine...")
        break

    print("Welcome to the Coffee Machine App")
    coffee_type = input("What would you like (espresso/latte/cappuccino/off): ")
    if is_off == "ok":
        print("BOO! HA Scared you")

    if coffee_type == "off":
        break

    if coffee_type == "report":
        print(f"You have {resources['water']} of water, {resources['milk']} of milk, and {resources['coffee']} of coffee.")

    if coffee_type == "latte":
        resources["water"] -= MENU[coffee_type]["ingredients"]["water"]
        resources["milk"] -= MENU[coffee_type]["ingredients"]["milk"]
        resources["coffee"] -= MENU[coffee_type]["ingredients"]["coffee"]
        print("Ok, one latte coming up.")

        money_inserted = float(input("You owe $2.50. Please insert money: "))

        if money_inserted >= 2.5:
            print("thank you")
        else:
            print("Sorry, that's not enough money. Money refunded.")

    if coffee_type == "espresso":

        if resources["water"] < MENU["espresso"]["ingredients"]["water"] or resources["coffee"] < MENU["espresso"]["ingredients"]["coffee"]:
            print("NO MORE INGREDIENTS PLEASE GET HELPER TO REFILL MACHINE")
            is_off = "off"
        else:
            resources["water"] -= MENU[coffee_type]["ingredients"]["water"]
            resources["coffee"] -= MENU[coffee_type]["ingredients"]["coffee"]
            print("Ok, one espresso coming up.")
            money_inserted = float(input("You owe $1.50. Please insert money: "))
            if money_inserted >= 1.5:
                print("thank you")
            else:
                print("Sorry, that's not enough money. Money refunded.")

    if coffee_type == "cappuccino":
        if resources["water"] < MENU["cappuccino"]["ingredients"]["water"] or resources["coffee"] < \
                MENU["cappuccino"]["ingredients"]["coffee"]:
            print("NO MORE INGREDIENTS PLEASE GET HELPER TO REFILL MACHINE")
            is_off = "off"
        else:
            resources["water"] -= MENU[coffee_type]["ingredients"]["water"]
            resources["coffee"] -= MENU[coffee_type]["ingredients"]["coffee"]
            print("Ok, one cappuccino coming up.")
            money_inserted = float(input("You owe $3.0. Please insert money: "))
            if money_inserted >= 3.0:
                print("thank you")
            else:
                print("Sorry, that's not enough money. Money refunded.")

    is_off = input("\nType 'ok' to make another drink or 'off' to turn off: ")

print("Machine turned off because of low resorses. Goodbye!")














