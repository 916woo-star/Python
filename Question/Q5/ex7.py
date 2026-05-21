phone_book = {"홍길동": "010-1234-5678", "김철수": "010-9876-5432", "이영희": "010-5555-6666"}
phone_book["박민수"] = "010-9999-0000"
phone_book["김철수"] = "010-9999-0000"
del phone_book["이영희"]
print("전화번호부 목록")

for name, number in phone_book.items():
    print(name, ":", number)

search_name= input("검색할 이름 입력")

if search_name in phone_book:
    print(search_name,'의 전화번호:',phone_book[search_name])
else:
    print("해당 이름이 전화번호부에 없습니다.")
