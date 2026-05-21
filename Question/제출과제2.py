file=open('C:/Users/Admin/MBCA/Python/Projects/files/scores.csv', 'r', encoding='UTF-8')

for line in file:
    name, kor, eng, math=line.split(',')
    if kor.strip().isdigit():
        kor=int(kor)
    if eng.strip().isdigit():
        eng=int(eng)
    if math.strip().isdigit():
        math=int(math)
        print(f"{name}학생의 총점은 {kor+eng+math}점이고 평균은 {(kor+eng+math)/3:.2f}점 입니다.")
file.close()







