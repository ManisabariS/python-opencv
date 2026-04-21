from functools import reduce

number_list = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
def square(number):
    return number *number
square_number_list = list(map(square,number_list))
print(square_number_list)

def even(number):
    if number %2==0 :
        return number
    return None

even_number_list = list(filter(even,number_list))
print(even_number_list)





result = reduce(lambda a,b: a+b, number_list)
print(result)