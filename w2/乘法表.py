#用嵌套循环输出 1—9 的九九乘法表，按行对齐排版，
# 每行第 i 行显示 i×1 到 i×i 的算式。
# 练习双层 for 循环、range() 和字符串格式化。
for i in range(1, 10):        
    for j in range(1, i + 1):   
        print(f"{j}*{i}={i*j}", end="\t")
    print()    