# 문제2.
# 사용자로부터 정수 2개를 입력받아서 둘 중 작은 값을 구하여 출력하는 프로그램을
# 작성하시오.
# 단, 같은 값이면 그 값이 출력되도록 하시오.

num1=int(input("첫 번째 정수를 입력하세요: "))
num2=int(input("두 번째 정수를 입력하세요: "))

if num1>num2 :
    print(f"더 큰 값은 {num1}입니다.")
    
elif num1<num2:
    print(f"더 큰 값은 {num2}입니다.")
elif num1==num2:
    print(f"{num1}과{num2}(은)는 같습니다.")

