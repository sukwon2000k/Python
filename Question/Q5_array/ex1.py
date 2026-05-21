# 문제 1.
# 빈 리스트(요소가 없는 리스트)를 만들고 프로그램 사용자로부터 총 5개의 정수를 입력
# 받아 리스트에 추가해보자.
# 그리고 입력이 끝나면 다음의 내용을 출력하도록 예제를 작성해보자.
#  - 입력된 정수 중에서 최대값
#  - 입력된 정수 중에서 최소값
#  - 입력된 정수의 총 합

blank=[]
a=int(input("첫 정수를 입려가세여:"))
b=int(input("두 번째 정수를 입려가세여:"))
c=int(input("셋수를 입려가세여:"))
d=int(input("넷 정수를 입려가세여:"))
e=int(input("다섯 정수를 입려가세여:"))
aa=[a,b,c,d,e]
blank.extend(aa)

print(max(blank))
print(min(blank))
print(sum(blank))