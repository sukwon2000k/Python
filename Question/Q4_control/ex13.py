# 문제1.
# 프로그램 사용자로부터 양의 정수를 하나 입력 받아서, 그 수만큼 "Hello World!"를
# 출력하는 프로그램을 작성해보자.

a=int(input("양의 정수를 입력하세요: "))
i=0

for i in range(a):
    if a<0:
        break
    print("Hello Wrold!")