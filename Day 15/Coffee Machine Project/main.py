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
is_off = input("at anny time you can turn off the coffee machine by typing off")
print("you can type report to see the report of ingredances.")
print("Welcome to the Coffee Machine App")
coffee_type = input("What would you like (espresso/latte/cappuccino):")
print("at anny time you can turn off the coffee machine by typing off")

if coffee_type == "report":
    print(f"you have {resources["water"],}of water {resources["milk"],} of milk and {resources["coffee"]} of caffee")

penny = .01
quarter = 0.25
dime = .10
nickel = .05


if coffee_type == "latte":
    resources["water"] -= MENU[coffee_type]["ingredients"]["water"]
    resources["milk"] -= MENU[coffee_type]["ingredients"]["milk"]
    resources["coffee"] -= MENU[coffee_type]["ingredients"]["coffee"]
    print("ok one latte coming up")
    a = input(f"you owe 2.5 dollars.")
    b = input(f"type in how many coins you need to pay ")
    if b == 2.5:
        q = input("thank you")


































