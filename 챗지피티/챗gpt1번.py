# 문제 20. 종합 문제 (미니 프로젝트)

# 사용자로부터 이름, 나이, 점수 3개를 입력받고:
# 출력:
# 이름: OOO
# 나이: OO
# 평균 점수: OO.OO
# 합격 여부: 합격/불합격

# 조건:

# 평균 계산
# 60점 이상 합격

name=input("이름을 입력하세요:")
age=int(input("나이를 입력하세요: "))
score1=float(input("국어 점수를 입력하세요: "))
score2=float(input("영어 점수를 입력하세요: "))
score3=float(input("수학 점수를 입력하세요: "))
average=(score1+score2+score3)/3
print(f"이름: {name}")
print(f"나이: {age}")
print(f"평균 점수: {average:.2f}")

if average>=60 :
    print('합격입니다.') 
else: print('불합격입니다.')






