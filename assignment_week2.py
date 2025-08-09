#empty list
my_list = []

#append to empty list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

print(my_list)

#insert to list
value = my_list.insert(2, 15)

print(my_list)

#extend with another list
my_list.extend([50, 60, 70])
print(my_list)

#remove from list
my_list.pop(-1)
print(my_list)

#sort in ascending order
my_list.sort(reverse=True)
print(my_list)

#find and print 30 from the list
if 30 in my_list:
 print(my_list.index(30))
else:
 print("30 is not in the list")