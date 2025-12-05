num=[1,2,3,4,2]
insert=num[5]
for i in range(len(num)):
    if num[i]-num[4]:
        num[i]=insert
        print(insert)