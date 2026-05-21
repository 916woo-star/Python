# 변수의 효용성 살펴보기
# 3단 구구단을 출력해주는 프로그램 요청 받았다..!!!
# 6단으로 개선..하는 과정이 비효율적...
# 단의 값을 가진 글자가 있다면 이를 이용하면.. 더 효율적..
#n=7
# print(n, "x", 1, "=", n*1)
# print(n, "x", 2, "=", n*2)
# print(n, "x", 3, "=", n*3)
# print(n, "x", 4, "=", n*4)
# print(n, "x", 5, "=", n*5)
# print(n, "x", 6, "=", n*6)
# print(n, "x", 7, "=", n*7)
# print(n, "x", 8, "=", n*8)
# print(n, "x", 9, "=", n*9)


# 변수에 대해서 알아보기
# 변수란. 데이터를 저장하는 메모리공간[비유, 음식을 담는 그릇]

# 변수를 만들기 [변수선언]
# 저장하고 싶은 값을 의미하는 변수명과 = 대입연산자로 값을 대입하면 됨
# 숫자 100을 저장하는 변수를 만들어보기
number= 100
print(number)
print('number') #따옴표를 사용하면 변수명number가 아니라 문자열데이터임

# 변수명을 한번 더 출력해도 그 값이 그대로 나옴.
print(number)
#파이썬언어는 + 와 같은 연산자를 사용할 수 있음.
print(10+20)
#변수명을 쓰면 그 값을 사용하기에.. 연산에 변수명 사용도 가능
print(number+30)
# 같은 변수명을 또 사용할 수 있으니...
print(number+number)
# 수학에 사용하는 제곱연산같은 것도 가능하겠네요..
print(number*number)

# 변수는 데이터(값)을 저장하는 메모리(RAM)공간 - RAM은 마치 엑셀처럼 공간이 구성되어 있음.
# 변수는 엑셀프로그램의 셀 한칸...정도로 인식하면 됨

# 볁수는 한번에 1개의 값만 가질 수 있음.
# 그렇기에 다른 값을 대입하면 이전에 가지고 있던 값은 없어짐[마치 엑셀의 셀처럼]
number=200
print(number)

# 변수에 값을 대입할때.. 식을 쓰면 연산의 결과가 대입됨.
number= 50+30
print(number)

# 대입연산자=는 오른쪽을 왼쪽에 대입하는 것임.. 순서를 바꾸면 다른의미가 됨
number=300
#300= number# error
print()

# 변수 이름을 쓰는 규칙
#1. 영문자 사용(대소문자 구별) - 가급적 소문자로만...
#2. 숫자 사용가능. 단, 첫글자 안됨
#3. 특수문자_만 가능함(띄어쓰기[공백문자]도 안됨)
#4. 변수명은 가급적 그값의 의미를 알 수 있는 이름을 권장함. 나이(age), 이름(name)... - 두 단어 이상일때는 스네이크 표기법 권장(p.72 참조)

# 같이 고민해보기[이름, 나이, 성별, 집주소, 회사주소, 성인인지 여부] 변수명 만들기
name= "sam"
age= 20
gender= 'male'
home_address="seoul" #snake case[변수나 함수명에 사용], camel case, pasca case[클래스명]
company_address="incheon"
is_adult=True #논리값...의 변수명은 보통 앞에 접두어로 ... is를 사용함

#위와 같은 네이밍컨벤션(관습)을 따르면.. 코드 해석이 용이함
#영단어를 모르는 경우는 .. 그냥 콩글리시로 .. 쓰는 편..
dan=5
print(dan, "x", 2, "=", dan*2)


# 파이썬3.x 버전부터 한글로 변수명 지정이 가능해짐.
나이=20
print(나이)
print()


# 가만 보니 변수는 값을 가지고 있는 메모리의 공간(문자)인데..왜 이름이 변수(variable)라고 명명한 이유??
# 이 공간의 값 변경이 가능하다는 것을 강조하고 싶은 것임..
100 # < -- 이건 언제나 100 [그래서 이런 값을 '리터럴 litera1 상수' 라고 부름]
#100=80 #error 상수는 값이 변경될 수 있음

# 변수는 값이 변경될 수있음

number=200
print(number)

number=300 # 기존의 200값이 사라지고 300으로 변경
print(number)

#변수끼리 연산도 가능
#벼수는 여러개 만들 수 있음. 단, 서로 구별하기 위해서 다른 이름을 사용해야함
number2= 400
print(number2)

#2개의 변수끼리 연산도 할 수있음
print(number + number2)
# 곧바로 연산결과만 출력하면 .. 이 값이 뭔지 모를 수 있음
# 그래서 연산에 사용한 값도 화면 같이 표시
print(number, number2, number+number2)
# 값 사이에 + =와 같은 연산기호가 같이 표시되면 의미파악이 용이...
print(number, "+", number2, "=", number+number2)
# 계산식을 print()안에 쓰니.. 좀 복잡해보임
number3= number+number2
print(number, "+", number2, "=", number3)

#월요일에 학습했던 내용의 복습차원에서.. ""문자열 포멧기능과 f-string을 이용하여 출력
print("{} + {} = {}".format(number, number2, number3))
print(f"{number} + {number2} = {number3}")

#변수를 만들때 값을 주지않으면 에러
#number4
#만들지 않은 변수명을 사용해도 에러
#print(number5)

# 프로그래밍에 사용하는 데이터가 숫자만 있지 않음. 이름, 로그인여부 등 .. 많은 종류의 데이터 유형이 존재함. 이를 자료형 data type 이라고 부름
# 변수는 모든 데이터를 저장할 수 있음.

# 파이썬에서는 여러종류의 자료형(데이터의 종류)이 지정되어 있음(존재함)
#1. 기본 자료형 : int, float, string, bool
#2. 배열 자료형 : list, tuple, dictionary, [set]
#3. 값이 없는 데이터 : None

# 자료형을 알고 구분하여 사용하는 것은 앞으로의 모든 학습에 중요함.
# 파이썬의 데이터의 타입을 알 수 있는 기능(function-함수)이 내장되어 있음.
print(type(10))
print(type(3.14))
print(type('hello'))
print(type("hello"))
print(type(True))

#변수는 저장하는 값의 종류에 따라 변수의 자료형이 결정됨
#자료형별로 변수에 저장해보기

a=10
b=5.55
c=False
d="sam"
e=None
#변수의 자료형을 확인해보기
print(type(a)) # int
print(type(b)) # float
print(type(c)) # bool
print(type(d)) # str
print(type(e)) # None
print("-----------------------------------")
print()

# C, Java, Kotlin과 같은 일반적인 네이티브 프로그래밍 언어는 특정 타입의 변수를 만들면 그 종류만 저장이 가능함. 이를[정적타입언어]라고 부름

# data 라는 이름의 변수 선언
data=10
print(data)
print(type(data))

data=3.14
print(data)
print(type(data))

data=30+50
print(data)
print(type(data))

data=False
print(data)
print(type(data))

data=10<50
print(data)
print(type(data))

data='hello'
print(data)
print(type(data))

# 조심
#data= hello

hello=500
data=hello
print(data)
print(type(data))

#가만보니.. 파이썬은.. 보이는 모습이 아니라 따옴표를 기반으로 문자열임을 인식함.
dadta = "1000"
print(data)
print(type(data))

#그렇기에..
print(data + 2000) #error : 문자열과 숫자 --- 에러...

print(int(data) + 2000)

#[여기서 잠깐] 숫자와는 다른, 문자열 데이터간의 + 연산자 [결합(연결)연산자]
data= 50+30 #plus 연산자(산술연산)
print(data)

data="aaa" + "bbb" #산술 덧셈이 아니라.. 결합(concatenate)연산
print(data)

#data= "hello" + 10 #error :  문자열 + 숫자 안됨.
#프로그래밍을 하다보면 문자열과 숫자의 결합이 필요한 경우가 매우 빈번함.
data= "hello" + str(10)
print(data)

#형변환은 필요한때 더 연습해볼 것임.
print("-----------------")
print()

#![결국]!
# 변수는 프로그램이 실행될때마다 그 값이 바뀔 수 있는 것은 변수로 만들어서 사용

#예를 들어. 사용자의 나이를 보여주는 프로그램을 만든다고 할 때..
print("당신의 나이는:", 20)
# 이렇게 20이라는 상수를 쓰면 매번 실행할떄마다 20살

#나이를 변수로 만들면..
age= 20
print("당신의 나이는:", age)

age= 30
print("당신의 나이는:", age)
#------------------------------------------------------------
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
#변수의 값을 개발자가 직접 기록해 놓으니.. 결국 .. 실행할때 마다 같은 나이만 출력됨
#개발자가 이 프로그램을 실행하는 사용자의 이름이나 나이같은 데이터를 미리 알수가 없음.
#그래서 파이썬은 사용잗의 값을 키보드로 입력받기 위한 기능(function-함수)을 제고함

#키보드 입력기능 : input()
# age= 20 #값을 쓰는 것 대신..
# age = input() # 여기서 코드의 실행이 멈춤. 터미널 창은 보면 멈춰있음. 사용자가 값을 입력해야 이 명령줄이 완료됨. 
# print('당신의 나이는:', age)

# 사용자 입력을 받기 위해 커서만 있으니..뭘 해야할지 알기 어려움..
# 그래서 좀 친절하게 나이를 입력하라고 안내문구 같은 것을 표시해주면 조헥ㅆ죠
# age= input("나이를 입력하세요: ")
# print('당신이 입력한 나이는:', age)

# #사용자 이름도 입력받아보기
# name= input('이름을 입력하세요: ')
# print(name, "님 환영합니다.")

# # 평균값을 입력하세요.
# average = input("평균 입력 : ")
# print("평균값:", average)

#정수,실수,문자열 모두 입력이 잘된 것처럼 보임. 근데 아주 주의할 것이 있음/
#!! 사용자의 모든 입력은 그 모습과 상관없이 '문자열'로만 입력됨

# age = input('나이 입력:')
# print('당신의 나이보다 5살 위는',age+5 )
# print('당신의 나이보다 5살 위는 ', int(age) + 5)
