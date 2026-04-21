from functools import reduce

price = [700, 1200, 3500, 350, 1300]

# Find products above 1000 and give me 10% discount to each product and tell me
# the sum all products before and after discount for products above 1000.

sum_of_all_items = reduce(lambda a,b: a+b, price)
print("sum_of_all_items: ",sum_of_all_items)

items_above_1000 = list(filter(lambda a:a>1000 ,price))
print("items_above_1000: ",items_above_1000)

sum_before_discount = reduce(lambda a,b:a+b,items_above_1000)
print("sum_before_discount: ",sum_before_discount)

items_above_1000_with_discount = list(map(lambda a: int(a-((a*10)/100)),items_above_1000))
print("items_above_1000_with_discount: ",items_above_1000_with_discount)

sum_after_discount = reduce(lambda a,b:a+b,items_above_1000_with_discount)
print("sum_after_discount: ",sum_after_discount)

print("difference_between_before_and_after_discount:", sum_after_discount - sum_before_discount).__reduce__()

