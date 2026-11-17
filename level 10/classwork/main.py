# num1 = 5
# num2 = '4'
# print(type(num1))
# print(type(num2))

# item_quantity = int(input("enter amount"))
# item_price = 7
# print("total pay:" + str(item_quantity * 7))

#1) მომხმარებელს შემოატანინეთ ნივთის რაოდენობა და ფასი. საბოლოოდ კი დააბრუნეთ მთლიანი საქონელის ღიღებულება
# item_quantity = int(input("enter amount:" ))
# item_price = 10
# print("total pay:" + str(item_quantity * 10))
# print("ბრუნვა:"item_quantity * item_price "gel")

# num1 = int(input("enter first number:"))
# operation = input("operation only:+ , - , % , / , * ")
# num2 = int(input("enter last "))

# if operation == "+":
#     print("total" , num1 + num2)

# elif operation == "-":
#     print("total:" , num1 - num2)

# elif operation == "%":
#     print("total:" , num1 % num2)

# elif operation == "/":
#     print("total:" , num1 / num2)

# elif operation == "*":
#     print("total:" , num1 * num2)

# else:
#     print("error try again")

# print(True or False)
# print(True or True)
# print(False or True)
# print(False or False)

# # and 
# print(True and True )
# print(True and False)
# print(False and True)
# print(False and False)

grade = int(input("score:"))
if grade > 90:
    print("A")

num = int(input("enter a nubmer:"))

if num > 0:
    print("positive")
elif num < 0:
    print("negative")

else:
    print("natural")


if num > 0:
    print("True")

if num % 2 == 0:
    print("even")