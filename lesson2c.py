# Dictionary
# Is a collection of key value pairs.
# It is represented using cali brackets {}

person={
    'firstname':'John',
    'lastname':'Doe',
    'Salary':5000,
    'favourite_colors':["blue","green","red"]        
}

print(person)

# updating the dictionary
person['age']=30
print(person)

person['Salary']=30000
print(person)

person['favourite_colors']=["purple","pink","yellow"]
print(person)

person['firstname']='Julie'
print(person)

# Adding items on the dictionary
person["passport"]="12deha05"
print(person)

# Deleting an item on the list
del person['lastname']
print(person)

del person['firstname']
print(person)

del person['Salary']
print(person)

person['Salary']=30000
print(person)

person['name']="Julie Tracy"
print(person)

person['id number']=135566673
print(person)

person["hobbies"]=["playing chess","coding","watcching podcasts"]
print(person)