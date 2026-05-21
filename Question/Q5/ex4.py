list1=[10, 20, 30, 40, 50]
list2=[1, 2, 3, 4, 5]

list3=[]

for i in range(len(list1)):
    a= list1[i]+list2[len(list2)-1-i]
    list3.append(a)

print("list3의 요소값")

for value in list3:
    print(value)
    

