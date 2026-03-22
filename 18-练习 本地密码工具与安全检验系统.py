import os
import random 
import string
import hashlib

DB_FILE="uer.db"

# 模拟了一个user.db  这个文件用来存放用户名和密码的
# username:zhangsan    pwd_hash:123.com
# 判断有没有这个文件   没有就返回一个空{}
# 有  就进去切割成一个列表进行返回
def load_users():
    user={}
    if not os.path.exists(DB_FILE):
        return user
    with open(DB_FILE,"r",encoding="utf-8") as f:
        for line in f:
            line=line.strip()
            if not line:
                continue
            username,pwd_word=line.split(":")
            user[username]=pwd_word
    return user

def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def check_password(password):
    if password.isdigit():   # 判断密码是否是纯数字 
        return False ,"不能是纯数字"
    if password.isalpha():
        return False,"不能是纯字母"
    if len(password)<8:              # 判断密码长度是否小于8位
        return False,"密码不能小于8位数"
    return True,"密码合规"

def generate(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%^&"
    password = ""
    for i in range(length):
        password += random.choice(chars)
    return password


def save_user(username,pwd_hash):
    with open(DB_FILE,"a",encoding="utf-8") as f:
        f.write(username+":"+pwd_hash+"\n")

def login(users):
    username=input("请输入账户").strip()
    password=input("请输入密码").strip()
    
    if username not in users:
        return
    if hash_password(password)==users[username]:
        print("登录成功")
    else:
        print("登录失败")

def register(user):
    username=input("请输入用户名").strip()
    if username in user:
        print("用户名存在")
        return
    password=input("请输入密码").strip()
    # 如果你输入的是空值   那么我们就系统自动产生密码
    if password=="":
        password=generate(password)
    
    ok,msg=check_password(password)
    if not ok:
        print("注册失败",msg)
        return
    
    pwd_hash= hash_password(password)
    save_user(username,pwd_hash)
    print("注册成功",msg)
    
def menu():
    print("\n======本地密码工具=======")
    print("1. 注册用户")
    print("2. 用户登录")
    print("3.生成随机密码")
    print("4.退出")

def main ():
    user=load_users()
    while True:
        menu()
        choice= input("请输入")
        if choice =="1":
            register(user)
        elif choice ==2:
            login(user)    
        elif choice ==3:
            pwd=generate()
            print("随机密码",pwd)
        elif choice ==4:
            print("退出系统")
            break
        else:
            print("无效选择")

main()