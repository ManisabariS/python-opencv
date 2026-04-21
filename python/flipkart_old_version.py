import random


class Flipkart_old:
    def find(self):
        prod =input("What product you are looking for?")
        list =  [100,200,300,400,500,600,700,800,900]
        random_index = random.randint(0, len(list)-1)
        price = list[random_index]
        is_payment_done=input("Please send money to this number '8072113094'. \nSay 'yes' if done or 'no' if not done : ")
        if is_payment_done == "yes":
            print(f"Your order {prod} is successfully placed and payment {price} is also received. \n THANK YOU!")
        elif is_payment_done == "no":
            print(f"Your order {prod} is not placed. Please complete payment now.\n THANK YOU!")
        else:
            print("Please enter valid input")
        return price

