# A list is mutable and is represented using squere brackets.[]

Cars=["Honda","Surf","Mazda","BMW","Subaru","Ferrari","Toyota"]
print(Cars)

# Accessing a single item on the list

print(Cars[2])

print(Cars[4])

print(Cars[3])

# Slicing- accesssing a section the list
print(Cars[1:4])

print(Cars[4:7])

print(Cars[2:6])

print(Cars[1:])

print(Cars[3:])


# Adding an item to a list

Cars.append("Range rover")

print(Cars)

Cars.append("Mercedes")

print(Cars)

# Inserting items in a list

Cars.insert(2,"Nissan")
print(Cars)

Cars.insert(4, "Maybach")

print(Cars)
        