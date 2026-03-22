import itertools

name=['zhangsan','zhanglaoba','lisis','zhangwu','alice']
birthdays =['1990','2020','1997','2024','1658']
hobbits=['music','reading','soccer','baseball','football']
locations=['huangshi','beijing','lundun','shanghai','sanya']

def pass_dict(names,birthdays,hobbits,locations):
    password=[]
    for name,birthday in itertools.product(names,birthdays):
        password.append(f"{name}{birthday}")
        password.append(f"{birthday}{name}")
    for hobbits,locations in itertools.product(hobbits,locations):
        password.append(f"{hobbits}{locations}")
        password.append(f"{locations}{hobbits}")
    return password


password_dict=pass_dict(name,birthdays,hobbits,locations)

for password in password_dict:
    print(password)

    
        