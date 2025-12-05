#Difference between maximun and minimum number in list
my_list=[4,5,9,1,7]
max=my_list[0]
min=my_list[0]
for i in range(len(my_list)):
    if my_list[i]> max:
        max=my_list[i]
print("Maximum number is:",max)
for i in range(len(my_list)):
    if my_list[i]<min:
        min=my_list[i]
print("The minimum number is:",min)
difference=max-min
print("The difference between maximum and minimum number is :",difference)