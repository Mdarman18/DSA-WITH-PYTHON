#revise of dsa class notes
num=[1,2,5,23,76,35,12,76,54,76,43,76]
first_maximum=num[0]
second_maximum=num[0]
for i in range(len(num)):
    if num[i]>first_maximum:
        first_maximum=num[i]
print("The first maximum number is :",first_maximum)
num = [x for x in num if x != 76]
print(num)
for i in range(len(num)):
    if num[i]>second_maximum:
        second_maximum=num[i]
print("The second maximum number is:",second_maximum)
for i in range(len(num)):
    if num[i]==first_maximum:
        num[i]=second_maximum
print(second_maximum)


