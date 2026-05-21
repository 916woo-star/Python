X1 = int(input("좌 상단의 x 좌표"))
Y1 = int(input("좌 상단의 y 좌료"))

X2 = int(input("우 하단의 x 좌표"))
Y2 = int(input("우 하단의 y 좌표"))

a = X2 - X1
b = Y2 - Y1

print("두 점이 이루는 직사각형의 넓이는", a * b)