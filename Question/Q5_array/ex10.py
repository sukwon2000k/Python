# 문제 10.
# 어느 교육원의 Python Programming 성적을 저장하는 프로그램을 만들어보다.
# 교육원의 Python Programming은 3개 반으로 운영되고 있다. 단, 각 반의 인원수는
# 서로 다를 수 있다.
# 프로그램 사용자가 3개반의 성적을 입력하기 전에 해당 반의 인원수를 입력할 수 있도록
# 하고 그 인원수 만큼 성적을 넣으면 다음 반의 인원수를 입력하는 방식으로 3개반의 모든
# 성적을 입력해보자.
# 모든 성적 입력이 끝났으면 그 값들을 출력해보고 각 반의 평균도 같이 계산되도록
# 해보자.
# 실행 예)
# [1반] 인원 수 입력 : 3
# [1반 1번] : 80
# [1반 2번] : 70
# [1반 3번] : 60
# [2반] 인원 수 입력 : 4
# [2반 1번] : 90
# [2반 2번] : 80
# [2반 3번] : 80
# [2반 4번] : 60
# [3반] 인원 수 입력 : 5
# [3반 1번] : 90
# [3반 2번] : 80
# [3반 3번] : 70
# [3반 4번] : 40
# [3반 5번] : 60
# --- Python Programming 성적표 ----
# [1반] 80 70 60 [평균 : 70.0] 
# [2반] 90 80 80 60 [평균 : 77.5]
# [3반] 90 80 70 40 60 [평균 : 68.0]
# -----------------------전체평균 : 71.67
# 최우수 반 : [2반] 
A_class=[]
B_class=[]
C_class=[]
ab=int(input("1반 인원 수 입력:"))
aC=ab
while ab!=0:
    score=int(input("성적을 입력하세요:"))
    A_class.append(score)
    ab+=-1

bb=int(input("2반 인원 수 입력:"))
bC=bb
while bb!=0:
    score=int(input("성적을 입력하세요:"))
    B_class.append(score)
    bb+=-1

cb=int(input("3반 인원 수 입력:"))
cC=cb
while cb!=0:
    score=int(input("성적을 입력하세요:"))
    C_class.append(score)
    cb+=-1

print("1반 성적")
for a in A_class:
    print(a)

print("2반 성적")
for b in B_class:
    print(b)

print("3반 성적")
for c in C_class:
    print(c)

print("--- Python Programming 성적표 ----")
print(f"[1반] {A_class} [평균: {(sum(A_class))/aC}]")
print(f"[2반] {B_class} [평균: {sum(B_class)/bC}]")
print(f"[3반] {C_class} [평균: {sum(C_class)/cC}]")
print("전체평균:",(sum(A_class)/aC+sum(B_class)/bC+sum(C_class)/cC)/3)

a_avg = sum(A_class) / aC
b_avg = sum(B_class) / bC
c_avg = sum(C_class) / cC
best = max(a_avg, b_avg, c_avg)

if best == a_avg:
    print("최우수반 : 1반")

elif best == b_avg:
    print("최우수반 : 2반")

else:
    print("최우수반 : 3반")