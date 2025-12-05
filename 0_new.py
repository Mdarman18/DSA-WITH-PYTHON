num=[1,2,5,23,76,35,12,76,54,76,43,76]
num.sort()  # sort in-place
new_num=num[0]
one_num=[]

for i in range(len(num)-1):  # stop before last index
    if num[i] > new_num:
        num[i] = num[i+1]     # replace with next value
        one_num.append(77)  # append only the changed value

print(one_num)


