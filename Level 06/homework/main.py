#2) მომხმარებელს შემოატანინეთ თავისი სახელი, გვარი, ასაკი და ქალაქი. შემდეგ ეს ინფორმაცია ერთ წინადადებად დაუბეჭდეთ ტერმინალში

#3) შექმენით ცვლადი სახელად celsius სადაც შეინახავთ მთელ რიცხვს. შემდეგ შექმენით ცვლადი სახელად fahrenheit, სადაც უნდა გამოთვალოთ წინა ცვლადის ტემპერატურა რამდენი ფაერენგეიტი იქნება. ასევე შექმენით ცვლადი kelvinრომელშიც შეინახავთ თუ რამდენი კელვინი იქნება celsius ცვლადში მოცემული რიცხვი, საბოლოოდ დაბეჭდეთ სამივე ცვლადი

#4) თითოეულ მათემატიკურ ოპერატორზე (+, -, *, /, %, **, //) შეასრულეთ 5 მაგალითი და დაბეჭდეთ შედეგი

#5) კომეტარებით ახსენით თუ რა განსხვავებაა /, //, და % მათემატიკურ ოპერატორებს შორის, დაწერეთ რას აკეთებს თითოეული


first_name = input("enter you first name:")
last_name = input("enter you last name:")
user_age = input("enter yuo age:")
city = input("enter you city:")

print(first_name + last_name + user_age + city)


celsius = float(input("temperature"))
fahrenheit = (celsius * 9/5)+ 32
kelvin = celsius + 237.15

print("celsius:", celsius)
print("fahrenheit:", fahrenheit)
print("kelvin:", kelvin )

print(5 + 6)
print(7 + 7)
print(10 + 200)
print(30 + 40)
print(90 + 80)

print( 100 - 200)
print(3-2)
print(50-50)
print(90-95)
print(20-1-1)

print(5 * 5)
print( 10 * 20)
print(300 * 400)
print(1 * 1)
print(0 * 0)

print(7 / 8)
print(600 / 300)
print(1 / 1)
print(2.5 / 3.6)
print(30.45 / 40)

print(6 % 4)
print(90 % 10)
print(50 % 5)
print(300 % 200)
print(500 % 2)

print(10 ** 5)
print(400 ** 3)
print(50 ** 9)
print(100 ** 1)
print(80 ** 0)

print(50 // 4)
print(80 // 3)
print(30 // 2)
print(10 // 1)
print(880 // 50)

# / გაყოფა ტოვებს floats 
# //  კი გამოაქვს ის თუ რამდენჯერ ჩაეტია პირველ რიცხვში მეორე
# % პროცენტს გამოაქვს ნაშთი
