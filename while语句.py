i=1
sum=0
while i<=100:
    sum+=i
    i+=1

print(sum)

#***************************
import random
num=random.randint(1,100)
guess_num=0
cishu=0
while guess_num!=num:
    guess_num=int(input("请输入数字："))
    cishu+=1
    if guess_num>num:
        print("大了")
    elif guess_num<num:
        print("小了")
    else :
        print("正确")

print(f"数字为{guess_num},猜了{cishu}次")


