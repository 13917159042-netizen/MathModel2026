mylist= ["python","c","java"]

index= mylist.index("python")
print(index)

mylist[1]="c++"
print(mylist)

mylist.insert(2,"c")

print(mylist)

mylist.append("1")
print(mylist)

mylist.extend([1,2,3])
print(mylist)

mylist= ["python","c","java"]
del mylist[2]
print(mylist)

mylist= ["python","c","java"]
element= mylist.pop(2)
print(mylist,"取出的元素为%s"%element)

#从第一个开始检索，删掉出现的第一个
mylist= ["c","python","c","java"]
mylist.remove("c")
print (mylist)

mylist.clear()
print(mylist)

mylist= ["c","python","c","java"]
count=mylist.count("c")
print(f"c的数量是{count}")

count=len(mylist)
print(f"列表中的总数量为{count}")