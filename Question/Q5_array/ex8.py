# 문제 8.
# 입력값들의 분포를 시각적으로 볼 수 있는 히스토그램을 만드는 프로그램을 작성하시오.
# 이 프로그램은 1부터 100이하의 정수 10개를 읽어야 하고, 1-10,11-20 등의 범위에
# 드는
# 값들의 횟수를 아래와 같이 출력하여야 한다.
#  1 - 10 : ****
# 11 - 20 : **
# 21 - 30 : *
# 31 - 40 : **
# ..........
# ..........
# ..........
# 91 -100 : *
blank={'1 - 10':'', '11 - 20':'', '21 - 30':'', '31 - 40':'',
        '41 - 50':'', '51 - 60':'', '61 - 70':'', '71 - 80':'', 
        '81 - 90':'', '91 - 100':''}

a=0
while a<10:
    his=int(input("1부터 100이하의 정수 10개를 입력하세요:"))
    if 100<his:
        print("잘못된 값을 입력하였습니다.")
    elif 90<his:
        blank['91 - 100']+='*'
        a+=1
    elif 80<his:
        blank['81 - 90']+='*'
        a+=1
    elif 70<his:
        blank['71 - 80']+='*'
        a+=1
    elif 60<his:
        blank['61 - 70']+='*'
        a+=1
    elif 50<his:
        blank['51 - 60']+='*'
        a+=1
    elif 40<his:
        blank['41 - 50']+='*'
        a+=1
    elif 30<his:
        blank['31 - 40']+='*'
        a+=1
    elif 20<his:
        blank['21 - 30']+='*'
        a+=1
    elif 10<his:
        blank['11 - 20']+='*'
        a+=1
    elif 1<=his:
        blank['1 - 10']+='*'
        a+=1
    else:
        print("잘못된 값을 입력하였습니다.")
for key, value in blank.items():
    print(f"{key} : {value}")

#AI
#     keys = list(blank.keys())

# a = 0

# while a < 10:

#     his = int(input("1부터 100이하의 정수 10개를 입력하세요: "))

#     if his < 1 or his > 100:
#         print("잘못된 값을 입력하였습니다.")

#     else:
#         index = (his - 1) // 10

#         blank[keys[index]] += '*'

#         a += 1

# for key, value in blank.items():
#     print(f"{key} : {value}")