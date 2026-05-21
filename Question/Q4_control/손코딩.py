x=10
under_20=x<20
print("under_20:",under_20)
print("not under_20:", not under_20)

import datetime

now= datetime.datetime.now()
print(now.year,"년")
print(now.month,"월")
print(now.day,"일")
print(now.hour,"시")
print(now.minute,"분")
print(now.second,"초")

if now.hour<12:
    print("현재 시각은 {}시로 오전입니다!".format(now.hour))
if now.hour>12:
    print("현재 시각은 {}시로 오후입니다!".format(now.hour))

if 3<=now.month<=5:
    print("이번 달은 {}월로 봄입니다!".format(now.month))

if 6<=now.month<=8:
    print("이번 달은 {}월로 여름입니다!".format(now.month))

if 9<=now.month<=11:
    print("이번 달은 {}월로 가을입니다!".format(now.month))

if now.month==12 or 1<=now.month<=2:
    print("이번 달은 {}월로 겨울입니다!".format(now.month))

last_number=2
if last_number ==0 \
    or last_number==2\
    or last_number==4:
    print("짝수입니다.")


x=10
y=2
if x>4:
    if y>2:
        print(x*y)
else:
    print(x+y)

output=''
for i in range(1,15):
    for j in range(14, i, -1):
        output +=' '
    for k in range(0,2*i-1):
        output += '*'
    output +='\n'

sum_value=0
limit=10000
i=1
while sum_value<limit:
    sum_value+=i
    i+=1
    
    print(f"{i-1}를 더할 때 {limit}를 넘으며 그때의 값은 {sum_value}입니다.")

max_value=0
a=0
b=0

# for i in range(1,101):
#     j=100-i
#     a=j
#     b=i
#     max_value=a*b
#     print("최대가 되는 경우: {}*{}={}".format(a,b,max_value))




for i in range(1, 100//2+1):
    j=100-i
    current=i*j
    if max_value<current:
        a=i
        b=j
        max_value=current
print("최대가 되는 경우: {}*{}={}".format(a,b,max_value))

