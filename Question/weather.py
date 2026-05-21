import pandas as pd

df = pd.read_excel(
    r"C:\Users\Admin\MBCA\Python\Projects\files\seoul_weather_2026.xlsx"
)

print(df)


# 'seoul_weather_2026.xlsx' 파일의 한줄데이터를 저장하는 클래스 설계(변수,생성자,출력기능) 해보기
class Weather:
    def __init__(self,지역, 높은온도, 낮은온도, 습도):
        self.지역=지역
        self.높은온도=높은온도
        self.낮은온도=낮은온도
        self.습도=습도

