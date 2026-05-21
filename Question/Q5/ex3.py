score_list=[]

count = int(input("학생 수 입력: "))

for i in range(count):
    while True:
        score = int(input(f'{i+1}번째 학생 성적 입력(0~100): '))

        if 0 <= score <= 100:
            score_list.append(score)
            break
        else:
            print("잘못된 입력입니다. 0~100 사이의 점수를 입력하세요")
        
average = sum(score_list) / len(score_list)

print('입력된 성적:', score_list)
print("평균: ",f"{average} ")
                                