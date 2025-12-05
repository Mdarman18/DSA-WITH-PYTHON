'''my_list=[4,5,9,1,7]
second_max = max(my_list)
print("The second maximum number is:", second_max)'''
#Question:- replace maximum number with zero.
my_list=[1,2,5,23,76,35,12,76,54,76,43,76]
maximum_number= max(my_list)
print("The  maximum number is:", maximum_number)
#my_list=[x for x in my_list if x != maximum_number]
for i in range(len(my_list)):
    if my_list[i]==maximum_number:
        my_list[i]=0
        print("Replace the maximum_number with zero",maximum_number)
#new_list
print(my_list)
