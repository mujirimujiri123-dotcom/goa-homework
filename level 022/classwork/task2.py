#2) იგივე სიაზე, slicing-ის გამოყენებით ამოჭერით სიის ქვესიები:
# 3-7-მდე
# 5-იდან 9-ის ჩათვლით
# მთლიანი სია უკუღმა
# 2-7-ის ჩათვლით 2-ის გამოტვებით
# 9-იდან 2-მდე პირიქთ მოყევით ყოველი მეორეს გამოტოვებით

program = ["c++", "css" , "html" , "java" , "javascript" , "c#" , "lua" , "kotlin" , "pyton", "c"]


print(program[3:8])

print(program[5:10])

print(program[10:1:-1])
print(program[2:7: 2])
print(program[9: 2 : -1])

full_name = "giorgi kirkitadze"
print(full_name[::-1])