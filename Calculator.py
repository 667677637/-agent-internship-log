def Function():
    print("欢迎使用计算器")
    num1=input("请输入第一个数字：")
    num1=float(num1)
    num2=input("请输入第二个数字：")
    num2=float(num2)
    operation=input("请输入运算符:")
    if operation=="+":                        #if判断冒号就好
      result=num1+num2
      print(f"运算结果是：{result:,.2f}")
    elif operation=="-":          #不同情况之间用elif判断，情况内部可以用if       result=num1-num2
       print(f"运算结果是：{result:,.2f}")
    elif  operation=="*":  
       result=num1*num2
       print(f"运算结果是：{result:,.2f}")
    elif operation=="/":
       if num2==0:
          return False
       else:
          result=num1/num2
          print(f"运算结果是：{result:,.2f}")
          
    elif operation=="%":   
       if num2==0:
                 return False
       else:
                 result=num1%num2
                 print(f"运算结果是：{result:,.2f}")
    else:
        print("输入的运算符不对，请重新输入")             


Function()