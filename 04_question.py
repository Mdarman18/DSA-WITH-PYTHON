#Question:- find maximun and minimum num
my_list=[4,5,9,1,7]
max=my_list[0]
min=my_list[0]
for i in range(len(my_list)):
    if my_list[i]> max:
        max=my_list[i]
print("Maxium number is:",max)
for i in range(len(my_list)):
    if my_list[i]<min:
        min=my_list[i]
print("The mimum number is:",min)