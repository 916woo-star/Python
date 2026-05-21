n=[]

count = int(input("입력할 문자열 개수:"))

for i in range(count):
    text=input(f"{i+1}번째 문자열 입력: ")
    n.append(text)

print("저장된 문자열들:")
for e in n:
    print(n)