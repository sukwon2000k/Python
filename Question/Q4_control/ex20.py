# 문제8. 
# 1이상 100미만의 정수 중에서 7의 배수와 9의 배수를 출력하는 프로그램을 작성해 보자. 
# 단! 7의 배수이면서 동시에 9의 배수인 정수는 한번만 출력해야 한다.
a=1
b=1
for i in range(1, 100):
        
    if i==7*a:

        print("7배수", i)

    elif i==9*b :
        # if i==9*b and i==7*a:   if 가 참이면 elif는 실행하지 않기때문에 안나옴
        #     None
        print("9배수", i)
    if i== 7*a:
        a+=1
    if i== 9*b:
        b+=1

# AI선생님
# for i in range(1, 100):

#     if i % 7 == 0 or i % 9 == 0:
#         print(i)
        