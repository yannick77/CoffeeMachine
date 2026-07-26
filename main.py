import sys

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

COIN_VALUES = {
    "quarters": 0.25,
    "dimes": 0.10,
    "nickels": 0.05,
    "pennies": 0.01,
}

total_money = 0

#continue_order = True


# TODO 4 Check if resources are sufficient for the selected order
def check_resources(selected_order):
    order_ingredients = MENU[selected_order]["ingredients"]


    for item in order_ingredients:
        #item will be water, milk or coffee
        if order_ingredients[item] >= resources[item]:
            print (f"Sorry there is not enough {item}, to complete this order.")
            return False
    print("\n"*2)
    return True

#This function updates the resources left after an order has been completed
def update_resources(order, money_received):
    order_ingredients = MENU[order]["ingredients"]
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    # Fetches the existing total or defaults to 0, adds the cash, and saves it
    resources["money"] = resources.get("money", 0) + money_received

#This function collates the coins received from the customer
def insert_coins():
    # Self-documenting dictionary for customer inputs
    print("Please insert coins.")
    inserted_coins = {
        "quarters": int(input("How many quarters?:")),
        "dimes": int(input("How many dimes?: ")),
        "nickels": int(input("How many nickels?: ")),
        "pennies": int(input("How many pennies?: "))
    }
    return inserted_coins

#Checks if the customer has inputted enough money to carry out the order
def check_funds(selected_order, inserted_coins):
    global total_money
    for coin in inserted_coins:
         total_money +=inserted_coins[coin]*COIN_VALUES[coin]
    print(f"You've inputted ${total_money} and your order cost ${MENU[selected_order]['cost']} \n")
    if total_money>=MENU[selected_order]["cost"]:
        print("Your order will be carried out")
        return True
    else:
        print("Sorry insufficient funds to complete this order. Your money will be return and this order will close")
        print("\n" * 10)
        return False
#Print system report when required
def print_report():
    print(f" Here is the Full System Report.")
    for item in resources:
        print(f"{item} : {resources[item]}")
    print("\n" *10)
#executes the order
def make_coffee(order, money_received):
    order_price = MENU[order]["cost"]
    change_given = round(money_received - order_price,2)
    print(f"You get your change back: ${change_given}")

    print(f"Here is your {order}. Please enjoy!")
    print("\n" * 10)
    update_resources(order,order_price)

def run_coffee_machine():
    while True:
        is_enough = True
        # TODO 1 Take the customers Order
        customer_order = input("What would you like to order ☕? We have: \n Espresso $1.50 \n Latte $2.50 \n Cappuccino $3.50 ").lower()

        if customer_order == "espresso" or customer_order == "latte" or customer_order == "cappuccino":
            is_enough =check_resources(customer_order)
        # TODO 2 Set an off switch for the Machine
        elif customer_order == "off":
            print("System shutdown initiated")
            sys.exit()
        # TODO 3 Program the capacity for Device Reports
        elif customer_order == "report":
            print_report()
            continue
        else:
            print("Sorry you've entered an invalid option. Please try again.")
            print("\n" * 10)
            continue

        if is_enough:
            # TODO 5 Ensure the transaction is successful by checking if user has enough funds
            coins_collected = insert_coins()
            # TODO 6 Make Coffee if resources and funds are sufficient
            if check_funds(customer_order,coins_collected):
                make_coffee(customer_order, total_money)








run_coffee_machine()