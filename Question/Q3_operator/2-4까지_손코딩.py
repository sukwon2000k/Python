#2-4 pg.135
#format() 함수로 숫자를 문자열로 변환하기
string_a="{}".format(10)
#출력하기
print(string_a)
print(type(string_a))

#2-4 pg. 136
#format() 함수로 숫자를 문자열로 변환하기
format_a="{}만원".format(5000)
format_b="파이썬 열공하여 첫 연봉 {}만 원 만들기".format(5000)
format_c="{}{}{}".format(3000, 4000, 5000)
format_d="{}{}{}".format(1, "문자열", True)

print(format_a)
print(format_b)
print(format_c)
print(format_d)

#2-4 pg. 137
#정수
output_a="{:d}".format(52)
#특정 칸에 출력하기
output_b="{:5d}".format(52) #5칸으로 만들기
output_c="{:10d}".format(52) #10칸으로 만들기
#빈칸을 영으로 채우기
output_d="{:05d}".format(52)
output_e="{:05d}".format(-52)

print("#기본")
print(output_a)
print("#특정 칸에 출력하기")
print(output_b)
print(output_c)
print("#빈칸을 0으로 채우기")
print(output_d)
print(output_e)

#2-4 pg.138
#기호와 함께 출력하기
output_f="{:+d}".format(52)
output_g="{:+d}".format(-52)
output_h="{: d}".format(52)
output_i="{: d}".format(-52)

print("# 기호와 함께 출력하기")
print(output_f)
print(output_g)
print(output_h)
print(output_i)

#2-4 pg.139
output_j="{:+5d}".format(52)
output_k="{:+5d}".format(-52)
output_l="{:=+5d}".format(52)
output_m="{:=+5d}".format(-52)
output_n="{:+05d}".format(52)
output_o="{:+05d}".format(-52)

print("#조합하기")
print(output_j)
print(output_k)
print(output_l)
print(output_m)
print(output_n)
print(output_o)

#2-4 pg.140
aa="{:f}".format(52.273)
ab="{:15f}".format(52.273)
ac="{:+15f}".format(52.273)
ad="{:+015f}".format(52.273)
print(aa)
print(ab)
print(ac)
print(ad)

#소수점 아래 자릿수 지정하기
ba="{:15.3f}".format(52.273)
bb="{:15.2f}".format(52.273)
bc="{:15.1f}".format(52.273)

print(ba)
print(bb)
print(bc)

#의미없는 소수점 제거하기
ca=52.0
cb= "{:g}".format(ca)
print(ca)
print(cb)

print("{}{}".format(1, 2, 3))




