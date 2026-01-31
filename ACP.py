import random

characters='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890'

length=int(input("How long would you like your password to be? "))

pass_length=range(0,length)
password=''

for i in pass_length:
    a=random.choice(characters)
    password=password+a
print("Your random generated password is", password)

passlist=list(password)
random.shuffle(passlist)
print("Your new shuffled password is ", passlist)
