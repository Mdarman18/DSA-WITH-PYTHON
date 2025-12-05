#Question:-   sum of maximun and minimum number in list
num=[1,2,5,23,76,35,12]
maximum_number=num[0]
minimum_number=num[0]
for i in range(len(num)):
    if num[i]>maximum_number:
        maximum_number=num[i]
print("The maximum number is:",maximum_number)
for i in range(len(num)):
    if num[i]<minimum_number:
        minimum_number=num[i]
print("The maximum number is:",minimum_number) 
sum=maximum_number+minimum_number
print("The sum of maximum and minimum number in list:",sum) 
        