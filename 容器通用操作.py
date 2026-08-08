mystr="abc 123 张三"

print(min(mystr))
print(max(mystr))

print(list(mystr))

mylist= [1,2,1,2,3,4]
print(set(mylist))

#其他容器转字符串后带引号

#通用排序功能
#排序后都变为列表
print(sorted(mylist))
print(sorted(mystr))
print(sorted(mylist,reverse=True))

