n = []

for i in range(5):
    a = int(input(f"{i+1}번째 정수 입력: "))
    n.append(a)

print("최대값 : ", max(n))
print('최소값 : ', min(n))
print('총 합 : ', sum(n))
