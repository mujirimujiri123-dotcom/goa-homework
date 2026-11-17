#1) ლოგიური ოპერატორების ყველა მაგალითი დაწერე პითონში, ესეიგი  not operator-ზე 2 მაგალითი, ხოლო or და and ოპერატორებზე 4 მაგალითი. დაბეჭდეთ თითოეულის შედეგი ყველა მაგლითში უნდა იყოს სხვდასხვა კომბინაცია true და false მნიშვნელობების. გვერდზე კომენტარის სახით მიუწერეთ პასუხი

# print(not True)#false
# print(not False)#true

# print(True or True) #true
# print(True or False)#true
# print(False or True)#true
# print(False or False)#false


# print(True and True)#true
# print(False and True)#false
# print(True and False)#false
# print(False and False)#false


#total - მთლიანი
#sum - ჯამი
# სანამ პირობა ჭეშმარიტია
total_sum = 0
for num in range(50 , 60):
    print(num)
total_sum += num
print(total_sum)

#for loop , cvladis saxeli , in , range , kodis bloki

#2) for ციკლის მეშვეობით გამოიტანეთ შემდეგი დიაპაზონების რიცხვები:
# Level 12

# 20-დან 40-მდე
# 15-იდან 60-მდე ყოველი მეორე
#  10-იდან 20-ის ჩათვლით

# ```
# for ციკლით შეკრიებთ კენტი რიცხვები 30-იდან 40-მდე
# ```

# for i in range(20 , 41):
#     print("luka")

# for i in range(15 , 61 , 2):
#     print(i)

# for i in range(10 , 20):
#     print(i)

# for i in range(20 , 1 ,  -1):
#     print(i)

# for i in range(30 , 40 , 3):
#     print(i)
    