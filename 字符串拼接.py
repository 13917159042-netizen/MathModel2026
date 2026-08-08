name ="mo"
introduction = "my name is: %s" % name
print(introduction)

age = 19
weight = 150
introduction2 = "my age is %s,my weight is %s"%(age,weight)
print(introduction2)

"""
字符串格式化
%s %d %f
"""

#精度控制
num1= 44
num2= 12.156
print("宽度8，小数精度2：%8.2d"%num1)
print("宽度8，小数精度2：%8.2f"%num2)

#格式化方法2 f“{占位}”
print(f"我是{name},我的年龄{num2}")

#格式化表达式
print("2*3的结果是：%d"%(2*3))
print("字符串的类型名为：%s"%type("mo"))