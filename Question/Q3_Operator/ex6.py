a=int(input("상품가격"))
b=int(input("받은돈"))

print("부가세",a*0.1)
print("잔돈",b-a-(a*0.1))