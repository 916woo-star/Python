import datetime as dt
now=dt.datetime.now().hour
a = input('대화내용: ')
if a=='안녕':
    print('안녕하세요')
elif a =='안녕하세요.':
    print('안녕하세요')
elif a == '지금 몇 시야?':
    print(f'지금은 {now}시 입니다.')
else:
    print('잘지내?')
