from flipkart_old_version import Flipkart_old as FS_OLD
class Flipkart (FS_OLD):
    product =""
    def __init__(self, user_name, password):
        self.user_name = user_name
        self.password = password
    def search(self):
        self.product =input("What product do you want?")
    def buy(self):
        print("Welcome to Flipkart")
        print(f"Thanks for buying {self.product}")
class Flipkart_V2 (Flipkart):
    def buy(self):
        is_done =input("Have you done payment? Say 'yes' or 'no'")
        if is_done == "yes":
            print(f"Thanks for buying {self.product}")
        else:
            print("Please complete payment first")



user1 = Flipkart_V2("Mani sabari", "1234")
user1.find()


