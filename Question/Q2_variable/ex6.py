# 문제6.
# 프로그램 사용자로부터 두개의 정수를 입력받아서 두 수의 뺄셈 과 곱셈의 결과를
# 출력하는 프로그램을 작성해 보자.
print("정수 두개를 입력하시면 두 정수의 뺄셈과 곱셈의 결과를 알려주는 프로그램입니다.")
str_num1=input("첫 번째 정수를 입력하세요: ")
str_num2=input("두 번째 정수를 입력하세요: ")

num1=int(str_num1)
num2=int(str_num2)

print(f"{num1}-{num2}={num1-num2}")
print(f"{num1}x{num2}={num1*num2}")


