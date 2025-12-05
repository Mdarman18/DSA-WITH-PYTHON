#Question:-product of first maximum and second maximum in given list.
my_list=[12,5,10,1,3,4,]
#first_maximum=my_list[0]
#econd_maximum=my_list[0]
first_max = max(my_list)
print("The first maximum number is:", first_max)
my_list.remove(first_max)
second_max = max(my_list)
print("The second maximum number is:", second_max)
product=first_max*second_max
print("The product of first maximum and second maximum:",product)
