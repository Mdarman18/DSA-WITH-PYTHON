#Question:-Find out second minimum number 
num=[23,11,221,23,31,3]
first_minimun=num[0]
second_minimun=num[0]
for i in range(len(num)):
    if num[i] < first_minimun:
     first_minimun=num[i]
num.remove(first_minimun)
for i in range(len(num)):
    if num[i]<second_minimun:
        second_minimun=num[i]
print("Second minimun is:",second_minimun)