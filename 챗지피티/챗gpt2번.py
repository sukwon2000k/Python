# 문제 1. 급여 계산기 (초과근무 포함)

# 시급과 근무 시간을 입력받아 급여를 계산하세요.

# 조건:
# 8시간 초과 시 초과분은 1.5배 지급
time=int(input("근무한 시간: "))
money=int(input("시급을 적으시오: "))
mymoney=time*money
bonus=(time-8)*(0.5*money)
if time>8:
    print(f"시급{money}x근무시간{time}+초과분{bonus}=급여{mymoney+bonus}")
else:
    print(f"시급{money}x근무시간{time}=급여{mymoney}")


#     time = int(input("근무한 시간: "))
# money = int(input("시급을 적으시오: "))

# if time > 8:
#     base = 8 * money
#     overtime = (time - 8) * money * 1.5
#     total = base + overtime
#     print(f"기본급+초과수당=급여{total}")
# else:
#     total = time * money
#     print(f"급여{total}")