import random
import string

def password_gen(lenght):
    upper = random.choice(string.ascii_uppercase)
    lower = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    special = random.choice("!@#$%^&*()")

    all_chars = string.ascii_uppercase + string.ascii_lowercase + string.digits + "!@#$%^&*()"
    remain = []
    
    for i in range(lenght-4):
        ch = random.choice(all_chars)
        remain.append(ch)

    pswrd_list = [upper, lower, digit, special] + remain
    random.shuffle(pswrd_list)

    return "".join(pswrd_list)




lenght = int(input("please enter the lenght of password: "))
times = int(input("how many times u want: "))
#password = password_gen(lenght)

for i in range(times):
    print(password_gen(lenght))



