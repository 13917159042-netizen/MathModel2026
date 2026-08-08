t1=(0,"hello",True,"hello")
t2=()
t3=tuple()

#定义单个元素的元组
t4=("hello",)

t5=((1,2),(3,4))
print(t5[1][1])

index=t1.index(True)
print(index)

print(t1.count("hello"))

#元组中嵌套列表，列表中元素可修改