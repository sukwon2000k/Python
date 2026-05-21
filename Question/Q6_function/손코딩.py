example_dictionary={
    '키A':'값A',
    '키B':"값B",
    '키C':"값C"
}
#딕셔너리의 items()함수 결과 출력하기
print("#딕셔너리의 items() 함수")
print("items():", example_dictionary.items())
print()

#for 반복문과 items()함수 조합해서 사용하기
print("#딕셔너리의 items()함수와 반복문 조합하기")

for key, element in example_dictionary.items():
    print("dictionary[{}]={}".format(key,element))

counter=0
def fibonacci(n):
    print("fibonacci({})를 구합니다.".format(n))
    global counter
    counter+=1
    if n==1:
        return 1
    if n==2:
        return 1
    else:
        print(n)
        return fibonacci(n-1)+fibonacci(n-2)
    
fibonacci(10)

dictionary={
    1:1,
    2:1
}

def fibonacci(n):
    if n in dictionary:
        #메모가 되어 있으면 메모된 값을 리턴
        return dictionary[n]
    else:
        #메모가 되어 있지 않으면 값을 구함
        output=fibonacci(n-1)+fibonacci(n-2)
        dictionary[n]=output
        return output
#함수를 호출합니다.
print("fibonacci(10):", fibonacci(10))
print("fibonacci(20):", fibonacci(20))
print("fibonacci(30):", fibonacci(30))
print("fibonacci(40):", fibonacci(40))
print("fibonacci(50):", fibonacci(50))





dictionary={
    1:1,
    2:1
}

def fibonacci(n):
    if n in dictionary:
        return dictionary[n]
    else:
        output=fibonacci(n-1)+fibonacci(n-2)
        dictionary[n]=output
        return output

print("fibonacci(10):", fibonacci(10))
print("fibonacci(20):", fibonacci(20))
print("fibonacci(30):", fibonacci(30))
print("fibonacci(40):", fibonacci(40))
print("fibonacci(50):", fibonacci(50))

def flatten(data):
    output=[]
    for item in data:
        if type(item)==list:
            output+=flatten(item)
        else:
            output.append(item)
    return output
example=[[1,2,3],[4,[5,6]],7,[8,9]]
print('원본:', example)
print("변환:", flatten(example))

mini=2
maxi=10
total=100
memo={}

def 문제(남은사람수, 최소사람수):
    key= str([남은사람수, 최소사람수])
    if key in memo:
        return memo[key]
    if 남은사람수<0:
        return 0
    if 남은사람수 ==0:
        return 1
    
    count=0
    for i in range(최소사람수, maxi +1):
        count+=문제(남은사람수 - i, i)
    
    memo[key]=count
    return count



#랜덤한 숫자를 만들기 위해 가져옵니다.
import random
#간단한 한글 리스트를 만듭니다.
hanguls = list("가나다라마바사아자차카타파하")
#파일을 쓰기 모드로 엽니다.
with open("info.txt", 'w') as file:
    for i in range(1000):
        #랜덤한 값으로 변수를 생성합니다.
        name= random.choice(hanguls)+random.choice(hanguls)
        weight= random.randrange(40, 100)
        height= random.randrange(140, 200)
        file.write("{}, {}, {}\n".format(name,weight,height))

with open('info.txt','r') as file:
    for line in file:
        #변수를 선언
        (name, weight, height)=line.strip().split(",")

        #데이터가 문제 없는지 확인합니다: 문제가 있으면 지나감
        if (not name) or (not weight) or (not height):
            continue
        bmi = int(weight)/((int(height)/100)**2)
        result=""
        if 25<=bmi:
            result='과체중'
        elif 18.5<=bmi:
            result = '정상체중'
        else:
            result = '저체중'

        #출력합니다.
        print('\n'.join([
            "이름: {}",
            "몸무게:{}",
            "키: {}",
            "BMI: {}",
            "결과: {}"
        ]).format(name,weight,height,bmi,result))
        print()

def test():
    print("함수가 호출되었습니다.")
    yield "test"

print("A 지점 통과")
test()

print("B 지점 통과")
test()
print(test())

def test():
    print("A 지점 통과")
    yield 1
    print("B 지점 통과")
    yield 2
    print("C 지점 통과")
try:
    output= test()
    print("D 지점 통과")
    a= next(output)
    print(a)
    print("E 지점 통과")
    b= next (output)
    print(b)
    print("F 지점 통과")
    c=next(output)
    print(c)
    next(output)    
except:
    print("제너레이터가 끝났습니다.")

books = [{
    "제목":"혼자 공부하는 파이썬",
    "가격": 18000
},{
    "제목":"혼자 공부하는 머신러닝+딥러닝",
    "가격": 26000
},{
    "제목":"혼자 공부하는 자바스크립트",
    "가격": 24000
},]

def 가격추출함수(book):
    return book["가격"]

print(min(books,key=가격추출함수))
print(max(books,key=가격추출함수))


def object_change2(f):
    f=[ 4,5,6]

e=[1,2,3]

print(e)
object_change2(e)
print(e)










