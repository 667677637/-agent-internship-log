def tikets(a):
    if a<0:
        print("年龄输入无效")
    elif a<=5:
        print("免票")
    elif a<=17:
        print("购买儿童票")
    elif a<=59:
        print("购买成人票")
    else :print("购买老人票")
age=int(input("请输入年龄: "))
tikets(age)