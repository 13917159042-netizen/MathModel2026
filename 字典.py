mydict= {"张三": 99,"李四": 34}
mydict2={}
mydict3=dict()

print(mydict)

score= mydict["张三"]
print(score)

mydict4={
    "张三":{
        "语文": 90,
        "数学": 98
    },
    "李四":{
        "语文": 80,
        "数学": 80
    }
}

print(mydict4)

print(mydict4["张三"]["数学"])

mydict= {"张三": 99,"李四": 34}
#字典遍历
#方法一:获取全部的keys
keys=mydict.keys()
print(keys)
for key in keys:
    print(key)
    print(mydict[key])

#方法二：直接用字典
for key in mydict:
    print(key)
    print(mydict[key])