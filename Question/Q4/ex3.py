a=int(input("변수1:"))
b=int(input("변수2:"))
c=int(input("변수3:"))

if a>b and a>c :
    max=a
elif b>a and b>c :
    max=b
else : 
    max=c

print('가장 큰 값:',max)
    
