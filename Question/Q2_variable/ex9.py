# 문제9.
# 프로그램 사용자로부터 두 개의 실수를 입력 받아서 2개의 변수를 저장하자.
# 그리고 두 변수의 사칙연산 결과를 출력해보자.

print("두 개의 실수를 입력하시면 두 수의 사칙연산 결과를 알려드립니다.")
str_num1=input("첫 번째 실수를 입력하세요: ")# num1=float(input("첫 번째 실수를 입력하세요"))식으로 간결하게
str_num2=input("두 번째 실수를 입력하세요: ")

float_num1=float(str_num1)
float_num2=float(str_num2)
print(f"{float_num1}+{float_num2}={float_num1+float_num2}")#띄어쓰기해서 가독성 높이기
print(f"{float_num1}-{float_num2}={float_num1-float_num2}")
print(f"{float_num1}x{float_num2}={float_num1*float_num2}")
print(f"{float_num1}/{float_num2}={float_num1/float_num2}")

#AI식
# print("두 개의 실수를 입력하시면 두 수의 사칙연산 결과를 알려드립니다.")

# num1 = float(input("첫 번째 실수를 입력하세요: "))
# num2 = float(input("두 번째 실수를 입력하세요: "))

# print(f"{num1} + {num2} = {num1 + num2}")
# print(f"{num1} - {num2} = {num1 - num2}")
# print(f"{num1} * {num2} = {num1 * num2}")

# if num2 != 0:
#     print(f"{num1} / {num2} = {num1 / num2}")
# else:
#     print("0으로 나눌 수 없습니다.")