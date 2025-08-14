import time

def hello_message():
    print("Welcome to our restaurant.")
    print("May we take your order..")
hello_message()

def menu ():
    print("1. Breakfirst")
    print("2. Lunch")
    print("3. Supper")
    print("0. Exit")
    option = eval(input("Enter your option: "))

    while True:
        if option == 1:
            light_meal = ["chai", "mandazi", "mkate", "mayai"]
            request = input("Pleace enter your choice: ")
            requests = eval(input("How many would you like? "))
            if request in light_meal:
                print(f"{request} is available. It will be with you shortly.")
                print("Enjoy your meal.")
            else:
                print("Processing...")
                time.sleep(1)
                print(f"{request} is current not available.")
                break

        if option == 2:
            heavy_meal = ["ugali managu", "chafua", "chips kuku"]
            request = input("Enter your choice: ")
            requests = eval(input("How many plates would you like? "))
            if request in heavy_meal:
                print(f"{request} is available.")
                print(f"{requests} plates will be with you shortly...Enjoy your meal.")
            else:
                print("Processing...")
                time.sleep(1)
                print(f"{request} is currently not available. ")
                break  

        if option == 3:
            heavier_meal = ["ugali samaki", "stew", "pilau"]     
            request = input("Enter your choice: ")
            requests = eval(input("How many plates would you like? "))
            if request in heavier_meal:
                print(f"{request} is available.")
                print(f"{requests} plates will be with you shortly...Enjoy your meal.")
            else:
                print("Processing...")
                time.sleep(1)
                print(f"{request} is currently not available.") 
                break      

        if option == 0:
            print("Goodbye!")
            quit()

menu()


        
    
