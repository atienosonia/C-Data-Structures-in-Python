tuplex = ("tuple", False, 3.2, 1)
print(tuplex)

# create a tuple with numbers
tuplex = (4, 6, 2,  8, 3, 1)
print(tuplex)

tuplex = tuplex + (9,)
print(tuplex)

# count the number of occurences if item 50 from a tuple
tuple1 = (50, 10, 60, 70, 50)
print(tuple1.count(50))

# create a tuple
tuplex = (2, 4, 3, 5, 4, 6, 7, 8, 6, 1)

slice = tuplex[3:5]
print(slice)

# if the start index is not defined then
# its taken from the beginning of the tuple
slice = tuplex[:6]
print(slice)