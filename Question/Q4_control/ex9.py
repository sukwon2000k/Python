# 문제9.
# 사용자로부터 정수 3개를 입력받아 아래를 수행하세요.
# 1. 세 수 중 가장 큰 값 출력
# 2. 세 수의 평균 계산
# 3. 평균이 70 이상이면 "통과", 아니면 "불합격" 출력
# 4. 평균이 정수인지 실수인지 판단하여 "정수 평균" 또는 "실수 평균" 출력
# (힌트: float은 소수점 아래가 있어요. 즉. 나눗셈의 나머지값이 있어요. )

a=int(input("첫 번째 정수를 입력하세요: "))
b=int(input("두 번째 정수를 입력하세요: "))
c=int(input("세 번째 정수를 입력하세요: "))

if a>b and a>c:
    max=a
    print(f"가장 큰 값은 {max}입니다.")
elif b>a and b>c:
    max=b
    print(f"가장 큰 값은 {max}입니다.")
else :
    max=c
    print(f"가장 큰 값은 {max}입니다.")

avr=(a+b+c)/3

if avr>=70:
    print("통과")
elif avr<70:
    print("불합격")

if type(avr)==float:
    print("실수평균",float(avr))
elif type(avr)==int:
    type(avr)==int
    print("정수평균",int(avr))







