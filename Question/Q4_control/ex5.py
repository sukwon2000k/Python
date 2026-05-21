# 문제5.
# 문제 4번의 내용을 if~else를 사용하여 해결하였는가? 이를 if~else의 한줄쓰기
# 문법인 삼항연산자를 이용하여 구현해 보자. (A if(조건) else B)

a=int(input("첫 번째 정수를 입력하세요: "))
b=int(input("두 번째 정수를 입력하세요: "))

print(f"{a}-{b}={a-b}") if a>b else print(f"{b}-{a}={b-a}")
