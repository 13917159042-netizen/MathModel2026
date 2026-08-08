num =10
if int(input("请输入第一次猜想的数字："))==num:
    print("正确")
elif int(input("不对，再猜一次："))==num:
    print("正确")
elif int(input("不对，再猜最后一次：")) == num:
    print("正确")
else :
    print("全部猜错，我想的是：%d"%num)