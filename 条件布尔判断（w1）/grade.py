score=input("请输入你的成绩：")
score=int(score)
if score>100 or score<0:
    print("输入的成绩不合法，请重新输入")
elif score>=90 :
    print("优秀")
elif score>=80:
    print("良好")
elif score>=70:
    print("中等")
elif score>=60:
    print("及格")   
else:
    print("不及格")