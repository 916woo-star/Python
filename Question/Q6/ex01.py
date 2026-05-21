class Weather:
    def __init__(self,월,평균기온,최고기온,최저기온,강수량,습도):
        self.월=월
        self.평균기온=평균기온
        self.최고기온=최고기온
        self.최저기온=최저기온
        self.강수량=강수량
        self.습도=습도
        
weathers=[
    Weather('1월',-1.5,5,-8,23,62),
    Weather('2월',1.2,8,-5,30,60),
    Weather('3월',6.8,15,-1,45,55),
    Weather('4월',12.5,21,5,70,52),
    Weather('5월',17.8,26,12,95,60),
    Weather('6월',22.5,29,18,150,72),
    Weather('7월',25.3,32,22,330,80),
    Weather('8월',26.1,34,23,270,78),
    Weather('9월',21,28,17,120,70),
    Weather('10월',15.2,22,9,60,58),
    Weather('11월',8.1,15,2,45,55),
    Weather('12월',1,7,-4,28,63)
]
print('월','평균기온(°C)','최저기온(°C)','강수량(mm)','습도(%)')
for weather in weathers:
    print(f"{weather.월:<6}\t{weather.평균기온:<14}{weather.최저기온:<14}{weather.강수량:<14}{weather.습도}")