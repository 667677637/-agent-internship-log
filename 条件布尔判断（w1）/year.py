def yearfunction(x):
    if x%4==0 and x%100!=0 or x%400==0:
        print("该年是闰年")
    else :print("该年是平年")
year=int(input("请输入年份:"))
yearfunction(year)