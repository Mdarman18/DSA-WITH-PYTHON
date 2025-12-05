#:-def insert_into_list(lst, index, value) 
# lst.insert(index, value)  # insert value at a given index
# return lst
def insert_into_list(lst, index, value):
    lst.insert(index, value)
    return lst

'''my_list = [45, 532, 52, 42, 12, 32]
new_list = insert_into_list(my_list, 2, 99)
print(new_list)  # Output: [45, 532, 99, 52, 42, 12, 32]'''
'''new=[2,3,4,22,1,3,33]
min_num=new[0]
for i in range(len(new)):
    if new[i]< min_num:
        min_num = new[i] 
print("minmun number is:",min_num)'''