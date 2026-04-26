import random
letters = ['a' ,'b' ,'c ', 'd' ,'e','f','g','i','j','k','l']
symbols = ['!','@','#','$','%','*','~','&']
numbers = ['1','2','3','4','5','6','7','8','9','o']





print("welcome to password generator:")
_letters = int(input("how many letters you want:\n"))
_symbol = int(input("how many symbol you want:\n"))
_numbers = int(input("how many numbers you want:\n"))



# password = ""
#
# for char in range(0,_letters):
#     password += random.choice(letters)
#
# for char in range(0,_symbol):
#     password += random.choice(symbols)
#
#
# for char in range(0,_numbers):
#     password += random.choice(numbers)
#
# print(password)


password_list=[]

for char in range(0,_letters):
    password_list += random.choice(letters)

for char in range(0,_symbol):
    password_list += random.choice(symbols)

for char in range(0,_numbers):
    password_list += random.choice(numbers)

print(password_list)
random.shuffle(password_list)
print(password_list)
#
password = ""
#
for char in password_list:
    password += char

# "\n"
#
print(f"your password is :{password}")


# for number in range(1,4):
#     print(number)
#


# import random
# letters = ['a' ,'b' ,'c ', 'd' ,'e','f','g','i','j','k','l']
# symbols = ['!','@','#','$','%','*','~','&']
# numbers = ['1','2','3','4','5','6','7','8','9','o']
#
#
# first=int(input("entr no of letters , in your password:\n"))
# second=int(input("enter numbers of symball , in your password\n"))
# third=int(input("enter how many number yuo want , in your password\n"))
#
# # password = ""
# # for char in range(0, first):
# #     password += random.choice(letters)
# #
# # for sym in range(0, second):
# #     password +=random.choice(symbols)
# #
# # for num in range(0,third):
# #     password +=random.choice(numbers)
# #
# #
# # print(password)
#
# password = []
# for char in range(0, first):
#     password += random.choice(letters)
#
# for sym in range(0, second):
#     password +=random.choice(symbols)
#
# for num in range(0,third):
#     password +=random.choice(numbers)
#
# print(password)
# print(random.shuffle(password))
# print(password)
#
# final_password = ""
# for char in password:
#     final_password+=char
#
# print(f"your password is {final_password}")




# my_num=[2,4,5,4,6,4,33,23,44,35,65,76,87,9,89,76,5,98,31,9,7,66,]
#
# print(my_num)
# print(my_num.copy())
# print(my_num.pop(21))






































