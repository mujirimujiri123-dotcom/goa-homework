#2) for ციკლის საშვალებით დაბეჭდეთ რიცხვები 0-იდან 20-მდე, შეამოწმეთ თითოეული რიცხვი ლუწია თუ კენტი, თუ ლუწია დაბეჭდეთ "even" თუ კენტია დაბეჭდეთ odd და გვერდზე მიუწერეთ ეს რიცხვი თითოეულ შემთხვევაში

for i in range(0 , 21):
    print(i)
    if i % 2 == 0:
        print("even" , i)
else:
    print("odd")

#3) while ციკლის საშვალებით დაბეჭდეთ რიცხვები 0-იდან 20-მდე, შეამოწმეთ თითოეული რიცხვი ლუწია თუ კენტი, თუ ლუწია დაბეჭდეთ "even" თუ კენტია დაბეჭდეთ odd და გვერდზე მიუწერეთ ეს რიცხვი თითოეულ შემთხვევაში
i = 0

while i <=20:
    if i % 2 == 0:
        print("even" , i)
    else:
        print("odd" , i)
    i += 1

#4) მომხმარებელს შემოატანინეთ სახელი და თუ ის თქვენს სახელს ემთხვევა დაბეჭდეთ "coincidence"

real_name = ""
name = input("enter name:")

while name != "mate":
    print("not coincidence")
    name = input("enter name:")

print("coincidence")

#5) მოხმარებელს შემოატანინეთ გამოცდის ქულა და შეინახეთ score ცვლადში ინტეჯერად, თუ ქულა მეტია 70-ზე დაუბეჭდეთ რომ გამოცდა გადალახა "passed" სხვა შემთხვევაში კი რომ ჩაიჭრა "failed"

grade =  int(input("enter your score"))
if grade > 70:
    print("passed")
if grade < 70:
    print("not passed")

#6) მომხმარებელს შემოატანინეთ ქულა score და შეინახეთ ცვლადში, როგორც integer.
# შემდეგ, ქულის მიხედვით განსაზღვრეთ შეფასება (grade):
# A – თუ score მეტია 80-ზე
# B – თუ score მეტია 60-ზე
# C – თუ score მეტია 40-ზე
# D – თუ score მეტია 20-ზე
# F – თუ score 20-ზე ნაკლებია

# ბოლოს, დაბეჭდეთ შესაბამისი grade

score = int(input("enter score: "))
if score >= 80:
    print("A")
elif score >= 60:
    print("B")
elif score >= 40:
    print("C")
elif score >= 20:
    print("D")
elif score <= 20:
    print("f")
print(grade)

#7) შექმენით პროგრამა რომელიც მომხმარებლისგან მიიღებს რიცხვს, შემდეგ დაადგენს დადებითია, უარყოფითი თუ ნული if-elif-else ის საშვალებით, თუ რიცხვი დადებითია შეამოწმეთ არის თუ არა ლუწი თუ არის დაბეჭდეთ "The number is positive and even." ხოლო სხვა შემთხვევაში დაბეჭდეთ "The number is positive and odd."

num1 = input("enter number:")
if num1 > 0:
    if num1 % 2 == 0:
        print("this number positive and even")
    else:
        print("this number positive and odd")
elif num1 < 0:
    print("this number negativ")
else:
    print("this number is zero")

#8) მომხმარებელს იქამდე შეეკითხეთ რიცხვები სანამ უარყოფით რიცხვს არ შემოიყვანს, while ციკლისა და input ინსტრუქციის საშვალებით, ასევე პირობითი განცხადებების დადებითობა/უარყოფითობის შესამოწმებლად, საბოლოოდ დაბეჭდეთ ყველა მიღებული დადებითი რიცხვის ჯამი
total = 0

num = int(input("enter negativ number:"))
while num >= 0:
    total += num
    num = int(input("enter negativ number:"))
print("total number" , total)

#9) შექმენით პროგრამა რომელშიც მომხმარებელმა უნდა შეიყვანოს რიცხვები, სანამ უარყოფითს არ შეიყვანს. დაბეჭდეთ შეყვანილი ლუწი და კენტი რიცხვების რაოდენობა გამოიყენეთ პირობითი განცხადებები
even = 0
odd = 0
program = int(input("enter negativ  number:"))
while program >= 0:
    if program % 2 == 0:
        even += 1
    else:
        odd += 1
        program = int(input("enter negativ number:"))
print("total even number:" , even)
print("total odd number:" , odd)


#10) მომხმარებელს 3 მცდელობა აქვს სწორი PIN კოდის შეყვანისთვის. თუ შეიყვანს სწორად, დაიბეჭდება "Access Granted", სხვა შემთხვევაში "Access Denied" გამოიყენეთ პირობითი განცხადებები

corect_pin = "1111"
attempts = 0
granted = False
while attempts < 3:
    pin = input("enter pin code:")
    attempts += 1
if granted:
    print("access granted")
else:
    print("access denied")

#11) მომხმარებელმა უნდა შეიყვანოს რიცხვები, სანამ -1-ს არ შეიყვანს. საბოლოოდ გამოიანგარიშოს შეყვანილი რიცხვების საშუალო
num1 = 0
count = 0
while num1 != -1:
    total += 1
    count += 1
    num = input("enter -1 number:")
if count > 0:
    average = total / count
    print("average:" , average)
else:
    print("number not entered:")

#12) მომხმარებელს შემოაყვანინეთ წინადადება, შემდეგ for ციკლისა და პირობითი განცხადებების საშვალებით დაბეჭდეთ ჯერ ხმოვნების, შემდეგ კი თანხმოვნების რაოდენობა (ხმოვნებად ჩათვალეთ სიმბოლოები: a, e, i, o, u ხოლო სხვა ყველა თანხმოვნად)

sentace = input("enter sentace")
total_even = 0
total_odd = 0
for i in sentace:
    for symbol in total_even:
        if symbol == i:
            total_even +=1
    for symbol in total_odd:
        if symbol == i:
            total_odd += 1
print(f"total_even" , total_even)
print(f"total odd" , total_odd)    

#13) მომხმარებელს შემოატანინეთ რიცხვი. თუ რიცხვი დადებითია, შეამოწმეთ შიგნით მეორე if-ით არის თუ არა ლუწი, თუ ლუწია დაბეჭდეთ "Positive and even", თუ არა "Positive and odd". ხოლო თუ რიცხვი უარყოფითია, შეამოწმეთ მეორე if-ით არის თუ არა 10-ზე ნაკლები, თუ ნაკლებია დაბეჭდეთ "Negative and small", სხვა შემთხვევაში "Negative and large"
number = int(input("enter a number:"))
if number > 0:
    if number % 2 == 0:
        print("positive and even")
    if number < 10:
        print("negativ and small")
    else:
        print("negativ and large")
    



