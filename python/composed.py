def add(a):
    return a+10
def multi(a):
    return a*10

def composed(a):
    return add(multi(a))

print(composed(2))

def loop(func,a):
    for i in range(a):
        print(i)
    func(a)
def func(a):
    print(f"Loop ran successfully for {a} times")

loop(func,999999999)