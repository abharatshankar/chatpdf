
# int - integer
from ast import List
from functools import reduce


age = 36
print(age)

type(age)
print(type(age))

loshmitha_age = 3.4

total = age + loshmitha_age
print(total)



# tuple - collection of items

fruits = ("apple", "banana", "cherry")
print(fruits[0])
print(fruits.count("banana"))
print(f"""The length of the fruits tuple is: {len(fruits)}""")
print("apple" in fruits)  # This will return True


# list - collection of items

fruits_list = ["apple", "banana", "cherry"]
fruits_list.append("orange")
print(fruits_list[0:2])
print(fruits_list[::-1])

# dict - collection of key-value pairs

person = {"name": "John", "age": 30, "city": "New York"}
print(person["name"])
print(person.get("age"))
person["age"] = 31
print(person["age"])

chai_order = dict(type="Ginger chai", size="Large", sugar=3)

if(chai_order.get('typee') == None):
    print("typee key is not present in the chai_order dictionary")
print(chai_order.get('typee'))
chai_order['type'] = "Masala chai"
print(chai_order['type'])


# set - collection of unique items

# unique_numbers = {1, 2, 3, 4, 5}
# print(unique_numbers)
# unique_numbers.add(6)
# print(unique_numbers)
# if 2 in unique_numbers:
#     print("2 is in the set")

# if 20  not in unique_numbers:
#     print("20 is not in the set")
#     ishaving20 = False

# nums = [10, 20, 30, 40, 50,60,70,80,88,98,100]
# print(f"nums length is : {len(nums)}")
# print(max(nums))
# #nums.reverse()
# #print(nums)
# # reversed_nums = []
# # for item in reversed(nums):
# #     print(item)
# #     reversed_nums.append(item)
# # print(f"nums: {reversed_nums}")
# new_order = list(reversed(nums))
# print(f"nums: {new_order}")

# print(f"nums: {new_order[1:3:2]}")

## 1. Create a list of 10 numbers and print the sum.
numsList = [3,4,5,6,7,8,9,10,11,12,13,14]

print(sum(numsList))

global totalSum
totalSum = reduce(lambda x,y: x+y , numsList)
print(f" lamda total : {totalSum}")

filtervar = filter(lambda x: x%2 == 0 , numsList)
print(filtervar)
 