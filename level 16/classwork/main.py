#1) მოსწავლეს შემოატანინეთ აურების რაოდენობა, შემდეგ ამის მიხედვით ჩასვით A-F-მდე ერთ-ერთ კატეგორიაში if-elif-else-ის გამოყენებით

# - A: 90 - 100 
# - B: 80-89
# - C: 70 - 79
# - D: 60 - 69
# - E: 50 - 59
# - F

# aura = input("aura:")
# if aura >= 90 and aura <=100:
#     print("A")
# elif aura >= 80 and aura <= 89:
#     print("B")
# elif aura >= 70 and aura <= 79:
#     print("c")
# elif aura >=60 and aura <= 69:
#     print("D")
# elif aura >= 50 and aura <= 59:
#     print("E")
# else:
#     print("F")    


#1) შექმენით მარტივი სახალისო თამაში, ეკითხებით პირველ რიგში კაი ბიჭია თუ არა, შემდეგ ამის მიხედვით ვითარდება სიუჟეტი

game = (input("kai Biwi xaar Tu programisti"))
if game =="programisti":
    print("mashin Shemodi goashi ragas elodebii")
elif game =="kai biwi var":
    print("mashin ert kitxvas dagisvam")
kitxva = (input("saxli iwvis da saxlshi oxti kai biWia ramdeni daiwveba"))
if kitxva =="kai biwebi ar iwvebian":
    print("sworia")
else:
    print("panchuri amovkrat")