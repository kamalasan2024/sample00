import os
import datetime

print("\n" * 5)

# Lists and Variables
list_foods = []
list_drinks = []
list_services = []
list_item_price = [0] * 100
navigator_symbol = "\\" if os.name == "nt" else "/"

var_discount_1 = 200
var_discount_2 = 1000
var_discount_3 = 5000
var_discount_1_rate = 0.05
var_discount_2_rate = 0.10
var_discount_3_rate = 0.15

def def_default():
    global list_item_order
    list_item_order = [0] * 100

def_default()

# Read Files
def def_full_file_reader():
    file_foods = open('files' + navigator_symbol + 'list_foods.fsd', 'r')
    for i in file_foods:
        list_foods.append(str(i.strip()))
    file_foods.close()

    file_drinks = open('files' + navigator_symbol + 'list_drinks.fsd', 'r')
    for i in file_drinks:
        list_drinks.append(str(i.strip()))
    file_drinks.close()

    file_services = open('files' + navigator_symbol + 'list_services.fsd', 'r')
    for i in file_services:
        list_services.append(str(i.strip()))
    file_services.close()

    for lst in [list_foods, list_drinks, list_services]:
        for i in range(len(lst)):
            if '$' in lst[i]:
                index = lst[i].index('$') - 1
                lst[i] = lst[i][:index] + ' ' * (20 - index) + lst[i][index + 1:]

def_full_file_reader()

# Sort and Load Prices
def def_file_sorter():
    global list_foods, list_drinks, list_services
    list_foods = sorted(list_foods)
    list_drinks = sorted(list_drinks)
    list_services = sorted(list_services)

    for i in range(len(list_foods)):
        list_item_price[i] = float(list_foods[i][list_foods[i].index("$") + 2:])

    for i in range(len(list_drinks)):
        list_item_price[40 + i] = float(list_drinks[i][list_drinks[i].index("$") + 2:])

    for i in range(len(list_services)):
        list_item_price[80 + i] = float(list_services[i][list_services[i].index("$") + 2:])

def_file_sorter()

# Main Menu
def def_main():
    while True:
        print("*" * 28 + "FOOD ORDERING SYSTEM" + "*" * 24 + "\n")
        print("*" * 31 + "MAIN MENU" + "*" * 32 + "\n"
              "\t(O) ORDER\n"
              "\t(R) REPORT\n"
              "\t(P) PAYMENT\n"
              "\t(E) EXIT\n" +
              "_" * 72)

        input_1 = input("Please Select Your Operation: ").upper()
        if len(input_1) == 1:
            if input_1 == 'O':
                print("\n" * 10)
                def_order_menu()
                break
            elif input_1 == 'R':
                print("\n" * 10)
                def_report()
                break
            elif input_1 == 'P':
                print("\n" * 10)
                def_payment()
                break
            elif input_1 == 'E':
                print("*" * 32 + "THANK YOU" + "*" * 31 + "\n")
                break
            else:
                print("\n" * 10 + f"ERROR: Invalid Input ({input_1}). Try again!")
        else:
            print("\n" * 10 + f"ERROR: Invalid Input ({input_1}). Try again!")

# Order Menu
def def_order_menu():
    while True:
        print("*" * 31 + "ORDER PAGE" + "*" * 31 + "\n"
              "\t(F) FOODS AND DRINKS\n"
              "\t(O) OTHER SERVICES\n"
              "\t(M) MAIN MENU\n"
              "\t(E) EXIT\n" +
              "_" * 72)

        input_1 = input("Please Select Your Operation: ").upper()
        if len(input_1) == 1:
            if input_1 == 'F':
                print("\n" * 10)
                def_food_drink_order()
                break
            elif input_1 == 'O':
                print("\n" * 10)
                def_other_services()
                break
            elif input_1 == 'M':
                print("\n" * 10)
                def_main()
                break
            elif input_1 == 'E':
                print("*" * 32 + "THANK YOU" + "*" * 31 + "\n")
                break
            else:
                print("\n" * 10 + f"ERROR: Invalid Input ({input_1}). Try again!")
        else:
            print("\n" * 10 + f"ERROR: Invalid Input ({input_1}). Try again!")

# Food and Drink Order
def def_food_drink_order():
    while True:
        print("*" * 26 + "ORDER FOODS & DRINKS" + "*" * 26)
        print(" |NO| |FOOD NAME|         |PRICE|   |  |NO| |DRINK NAME|        |PRICE|")

        i = 0
        while i < len(list_foods) or i < len(list_drinks):
            var_space = 2 if i <= 8 else 1
            food = f" ({i+1})" + " " * var_space + list_foods[i] + "  | " if i < len(list_foods) else " " * 36 + "| "
            drink = f"({41+i}) " + list_drinks[i] if i < len(list_drinks) else ""
            print(food, drink)
            i += 1

        print("\n (M) MAIN MENU                   (P) PAYMENT                   (E) EXIT\n" + "_" * 72)
        input_1 = input("Please Select Your Operation: ").upper()
        if input_1 == 'M':
            print("\n" * 10)
            def_main()
            break
        if input_1 == 'E':
            print("*" * 32 + "THANK YOU" + "*" * 31 + "\n")
            break
        if input_1 == 'P':
            print("\n" * 10)
            def_payment()
            break
        try:
            num = int(input_1)
            if (1 <= num <= len(list_foods)) or (41 <= num <= 40 + len(list_drinks)):
                item = list_foods[num-1] if num <= 40 else list_drinks[num-41]
                print("\n" + "_" * 72 + "\n" + item)
                input_2 = int(input("How Many You Want to Order?: "))
                if input_2 > 0:
                    list_item_order[num - 1] += input_2
                    print("\n" * 10 + "Successfully Ordered!")
                    def_food_drink_order()
                    break
                else:
                    print("\n" * 10 + f"ERROR: Invalid Quantity ({input_2}). Try again!")
        except:
            print("\n" * 10 + f"ERROR: Invalid Input ({input_1}). Try again!")

# Other Services
def def_other_services():
    while True:
        print("*" * 29 + "OTHER SERVICES" + "*" * 29)
        print(" |NO| |SERVICE NAME|      |PRICE|")

        for i in range(len(list_services)):
            print(f" ({81+i}) {list_services[i]}")

        print("\n (M) MAIN MENU                   (P) PAYMENT                   (E) EXIT\n" + "_" * 72)
        input_1 = input("Please Select Your Operation: ").upper()
        if input_1 == 'M':
            print("\n" * 10)
            def_main()
            break
        if input_1 == 'E':
            print("*" * 32 + "THANK YOU" + "*" * 31 + "\n")
            break
        if input_1 == 'P':
            print("\n" * 10)
            def_payment()
            break
        try:
            num = int(input_1)
            if 81 <= num < 100:
                print("\n" * 10)
                print("Successfully Ordered: " + list_services[num-81])
                list_item_order[num-1] = 1
                def_other_services()
                break
            else:
                print("\n" * 10 + f"ERROR: Invalid Input ({input_1}). Try again!")
        except:
            print("\n" * 10 + f"ERROR: Invalid Input ({input_1}). Try again!")

# Report
def def_report():
    while True:
        print("*" * 33 + "REPORT" + "*" * 33 + "\n")
        try:
            file_report = open('files' + navigator_symbol + 'report.fsd', 'r').read()
            print(file_report)
        except FileNotFoundError:
            print("No report file found yet.")

        print("\n(M) MAIN MENU          (E) EXIT\n" + "_" * 72)
        input_1 = input("Please Select Your Operation: ").upper()
        if input_1 == 'M':
            print("\n" * 10)
            def_main()
            break
        elif input_1 == 'E':
            print("*" * 32 + "THANK YOU" + "*" * 31 + "\n")
            break
        else:
            print("\n" * 10 + f"ERROR: Invalid Input ({input_1}). Try again!")

# Payment
def def_payment():
    while True:
        print("*" * 32 + "PAYMENT" + "*" * 33 + "\n")
        total_price = 0
        report_new = "\n\n\n" + " " * 17 + "*" * 35 + "\n" + " " * 17 + "DATE: " + str(datetime.datetime.now())[:19] + "\n" + " " * 17 + "-" * 35

        for i in range(len(list_item_order)):
            if list_item_order[i] != 0:
                if i < 40:
                    report_new += f"\n{' ' * 17}{list_foods[i]}  x  {list_item_order[i]}"
                    print(f"{' ' * 17}{list_foods[i]}  x  {list_item_order[i]}")
                elif i < 80:
                    report_new += f"\n{' ' * 17}{list_drinks[i-40]}  x  {list_item_order[i]}"
                    print(f"{' ' * 17}{list_drinks[i-40]}  x  {list_item_order[i]}")
                else:
                    report_new += f"\n{' ' * 17}{list_services[i-80]}"
                    print(f"{' ' * 17}{list_services[i-80]}")
                total_price += list_item_price[i] * list_item_order[i]

        discount = 0
        if total_price > var_discount_3:
            discount = var_discount_3_rate
        elif total_price > var_discount_2:
            discount = var_discount_2_rate
        elif total_price > var_discount_1:
            discount = var_discount_1_rate

        if discount > 0:
            discount_amount = total_price * discount
            total_price -= discount_amount
            report_new += f"\n{' ' * 17}{'-' * 35}\n{' ' * 17}DISCOUNT RATES:      % {discount * 100}\n{' ' * 17}DISCOUNT AMOUNTS:   $ {round(discount_amount, 2)}"

        report_new += f"\n{' ' * 17}{'-' * 35}\n{' ' * 17}TOTAL PRICES:       $ {round(total_price, 2)}\n{' ' * 17}{'*' * 35}"
        print(f"\n{' ' * 17}{'-' * 35}\n{' ' * 17}TOTAL PRICES:       $ {round(total_price, 2)}")

        print("\n (P) PAY           (M) MAIN MENU           (R) REPORT          (E) EXIT\n" + "_" * 72)
        input_1 = input("Please Select Your Operation: ").upper()
        if input_1 == 'P':
            print("\n" * 10 + "Successfully Paid!")
            with open('files' + navigator_symbol + 'report.fsd', 'a') as file_report:
                file_report.write(report_new)
            def_default()
            def_main()
            break
        elif input_1 == 'M':
            print("\n" * 10)
            def_main()
            break
        elif input_1 == 'R':
            print("\n" * 10)
            def_report()
            break
        elif input_1 == 'E':
            print("*" * 32 + "THANK YOU" + "*" * 31 + "\n")
            break
        else:
            print("\n" * 10 + f"ERROR: Invalid Input ({input_1}). Try again!")

# Start the program
def_main()
