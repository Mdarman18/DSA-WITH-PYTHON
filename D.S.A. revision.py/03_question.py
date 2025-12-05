my_list=[4,5,9,1,7]
first_max=my_list[0]
second_max=my_list[0]
for i in range(len(my_list)):
    if my_list[i]> first_max:
        first_max=my_list[i]
my_list.remove(first_max)
for i in range(len(my_list)):
    if my_list[i]>second_max:
        second_max=my_list[i]
print("The second maximun number is:",second_max)