counter = 0;
def model_execute (number):
    print("Model is executed successfully with the input of ", number)
while True:
    counter += 1
    num = int(input("Enter a number: "))
    if num % 2 == 0:
        if(counter ==4):
            print(f"Totally you tried more that {counter-1} times, So model_execute is called by override function")
            model_execute(num)
            counter = 0
            break
        print("***WARNING***:The number", num, "is even, Please Enter odd number only! ")
    else:
        model_execute(num)
        counter = 0
        break

