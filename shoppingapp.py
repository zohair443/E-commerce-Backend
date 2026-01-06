import time
cart = []
total_price = 0.0
print("Welcome to Marketplace")
print("Enter your Credentials")
def login(user, passw):
    credentials = {'Jake': 'Jake123', 'John': 'John123'}
    if user in credentials and credentials[user] == passw:
        time.sleep(1)
        print("Login successful")
        time.sleep(1)
        return True
    else:
        print("Incorrect login ID or Password")
        return False
while True:
    user = input("Enter Username: ")
    passw = input("Enter Password: ")
    if login(user, passw):
        break
while True:
    options = input("What would you like to do?\n"
                    "1. Add products to Cart\n"
                    "2. Remove products from cart\n"
                    "3. View your cart\n"
                    "4. Pay here\n"
                    "5. Exit\n")
    if options == '1':
        while True:
            catalog = input("Which product would you like to select?\n"
                            "1.Boots---$69.99\n"
                            "2. Coats---$99.99\n"
                            "3. Jackets---$149.99\n"
                            "4. Caps---$4.99\n"
                            "5. Exit\n")
            if catalog == '1':
                print("Boots have been added to the cart")
                time.sleep(1)
                cart.append('boots')
                total_price += 69.99
            elif catalog == '2':
                print("Coat has been added to the cart")
                time.sleep(1)
                cart.append('coat')
                total_price += 99.99
            elif catalog == '3':
                print("Jacket has been added to the cart")
                time.sleep(1)
                cart.append('jacket')
                total_price += 149.99
            elif catalog == '4':
                print("Cap has been added to the cart")
                time.sleep(1)
                cart.append('Cap')
                total_price += 4.99
            elif catalog == '5':
                print("returning to main menu")
                time.sleep(3)
                break
            else:
                print("incorrect option selected")
    elif options == '2':
        remove = input("Which item would you like to remove?\n")
        if remove.lower() in [item.lower() for item in cart]:
            cart.remove(remove.lower())
        else:
            print("No such item in cart")
    elif options == '3':
        print('The items in your cart are as follows: ', cart)
    elif options == '4':
        if len(cart) == 0:
            print("Fill your cart first")
        else:
            payment = int(input('Select Payment option\n'
                                '1. PayPal\n'
                                '2. UPI\n'
                                '3. Online Banking\n'))
            if payment in [1, 2, 3]:
                print("You will be shortly redirected to the portal for Unified Payment Interface to make a payment of $", round(total_price, 2))
                time.sleep(2)
                print("Thank you for shopping with us")
                time.sleep(5)
                break
            else:
                print("Incorrect input")
    elif options == '5':
        print("Exiting App")
        time.sleep(3)
        break
    else:
        print("Incorrect option selected")
