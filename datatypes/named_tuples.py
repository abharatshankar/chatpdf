# import requests
# from collections import namedtuple

# # Define a named tuple to represent a user
# User = namedtuple('User', ['id', 'name', 'email'])
# response = requests.get('https://jsonplaceholder.typicode.com/users/1')
# data = response.json()
# user = User(id = data.get('id'), name = data.get('name'), email = data.get('email'))
# print(user)
# print(user.name)

# Person = namedtuple('Person', ['first_name','last_name', 'age'])
# person = Person(first_name='John', last_name='Doe', age=30)
# print(person.first_name)

nums = [2,3,4,5,6,7,8]

squares = [ x * x  for x in nums if(x%2 ==0) ]

print(squares)

#removing duplicates from array 
duplicate_arr = [2,2,3,3,4,5,6,6,7,8]
unique_arr = list(dict.fromkeys(duplicate_arr))
print(unique_arr)

another_unique = list({x: x for x in duplicate_arr} )

print(another_unique)

text = "programming"
seen = set()
unique_str = "".join(ch for ch in text if not(ch in seen or seen.add(ch)))