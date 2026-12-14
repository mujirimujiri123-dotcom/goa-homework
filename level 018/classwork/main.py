#1) დაბეჭდეთ 3+2=5 და 2*5=10 ოღნდ 10 და 5 თქვენით კი არ ჩაწეროთ სტრინგის შიგნით ტექსტად არამედ მათემატიკურად გამოთავლევინეთ გამოსახულება პროგრამას, რისთივსაც დაგჭირდბათ fstring. ასევე სტრინგშ გამოიტანეთ my name is და თქვენი სახლელი ოღონდ რომელიც ცლვადშია შენახული
# my_name = "mate mujiri"
# num1 = 3
# num2 = 2
# print(f" my name is{my_name} 3 + 2 udris={3 + 2}  and {2 * 5} udris 10-s")

#2) მოხმარებელს კითხეთ წინადადება, შემდეგ ჩააწერინეთ ის ასოები რომლის დათვლაც სურს. ამის შემდეგ კი ორმარგი ციკლის მეშვეობით ჯერ განიხილეთ წინადადება და წინადადები თითოეული ასო რომ შეადაროთ ყოველ დასათათვლელ ასოს გამოიყენეთ ორმაგი ციკლით
sentance = input("write sentance:")
letter_count = input("daweret romeli simbolos datvla gsurt")

letter_count = 0

for symbol in sentance:
    for aso in letter_count:
        if symbol == aso:
            letter_count += 1

print(f"asoebis raodenoba {letter_count}")

#sia aris elementebis raodenoba sadac shemiZlia nebismieri tipir elementi mqondes
#yvela elementis agsaniSnad saWiroa mzimist agnishvna


city ={"tbilisi" , "qutaisi" , "terjola" , "batumi" , "foti" , "Telavi" , "zugdidi" , "soxumi" , "gurjaani"}
print(city[0])
print(city[1])
print(city[2])
print(city[3])
print(city[4])
print(city[5])
print(city[6])
print(city[7])
print(city[8])
print(city[9])
