num=[1,2,5,23,76,35,12,76,54,76,43,76]
first_maximum=num[0]
for i in range(len(num)):
    if num[i]>first_maximum:
        first_maximum=num[i]
print("The first maximum number is :",first_maximum)
#print(first_maximum)
first_maximum_indices=[]
for i in range(len(num)):
    if num[i]==first_maximum:
        first_maximum_indices.append(i)
print("The poisition of first maximum number :",first_maximum_indices)
positions = [i for i, val in enumerate(num) if val == first_maximum]#doubt

num = [x for x in num if x != first_maximum]#doubt
print(num)
second_maximum=num[0]
for i in range(len(num)):
    if num[i] > second_maximum:
        second_maximum = num[i]
print("The second maximum number is:", second_maximum)
for index in positions:
    num.insert(index, first_maximum)

num= [second_maximum if x == first_maximum else x for x in num]#doubt
print(num)




