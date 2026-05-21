# 문제1.
# 사용자로부터 문자열을 입력받아 변수 message 라는 변수에 할당하세요.
# 이 문자열의 길이를 출력하고, 첫 번째 문자와 마지막 문자를 출력하는 코드를
# 작성하세요.
# 입력 예)
# message= 'Python is fun!'
# 출력
# 문자열의 길이: 14
# 첫 번째 문자: P
# 마지막 문자: !

message=input("문자를 입력하세요: ")
print("글자 수: ", len(message))
print("첫 번째문자:", message[0])
print("마지막 문자:", message[-1])