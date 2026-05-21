#2-1 pg.95

print("문자 선택 연산자에 대해 알아볼까요?")
print("안녕하세요"[0])
print("안녕하세요"[1])
print("안녕하세요"[2])
print("안녕하세요"[3])
print("안녕하세요"[4])

#2-1 pg.96

print("문자를 뒤에서부터 선택해 볼까요?")
print("안녕하세요"[-1])
print("안녕하세요"[-2])
print("안녕하세요"[-3])
print("안녕하세요"[-4])
print("안녕하세요"[-5])

#2-3 pg.115
#변수 선언과 할당
pi=3.14159265
r=10

#변수참조
print("원주율=", pi)
print("반지름=", r)
print("원의둘레=", 2*pi*r)
print("원의넓이=", pi*r*r)

#2-3 pg.120
#입력받은 값의 자료형 확인
#입력을 받습니다.
string=input("입력> ")
#출력합니다
print("자료: ", string)
print("자료형:", type(string))

#입력 받은 값의 덧셈
#입력을 받습니다.
string=input("입력> ")
#출력합니다.
#print("입력+100:", string+100)#error

#int()함수 활용하기
string_a=input("입력> ")
int_a=int(string_a)

string_b=input("입력> ")
int_b=int(string_b)

print("문자열 자료:", string_a+string_b)
print("숫자 자료:", int_a+int_b)

#2-3pg.122
#int()함수와 float()함수 활용하기
output_a=int("52")
output_b=float("52.273")

print(type(output_a), output_a)
print(type(output_b), output_b)

#int()함수와 float()함수 조합하기
input_a=float(input("첫 번째 숫자> "))
input_b=float(input("두 번째 숫자> "))

print("덧셈 결과:", input_a+input_b)
print("뺄셈 결과:", input_a-input_b)
print("곱셈 결과:", input_a*input_b)
print("나눗셈 결과:", input_a/input_b)

#str()함수를 사용해 숫자를 문자열로 변환하기
output_a=str(52)
output_b=str(52.273)
print(type(output_a), output_a)
print(type(output_b), output_b)

#inch단위를 cm단위로 변경하기
#숫자를 입력받습니다.
raw_input=input("inch 단위의 숫자를 입력해주세요: ")
#입력받은 데이터를 숫자 자료형으로 변경하고, cm단위로 변경합니다.
inch=int(raw_input)
cm=inch*2.54
#출력합니다.
print(inch, "inch는 cm 단위로", cm, "cm입니다.")

