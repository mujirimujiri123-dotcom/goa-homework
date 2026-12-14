#2) შექმენით სია fruits = [ვაშლი, ბანანი, ატამი, მსხალი, ალუბალი] და დაბეჭდეთ მესამე ელემენტი
fruits = ["vashli", "banani", "msxali", "alubali"]
print(fruits[2])

#3) შექმენით სია numbers = [10, 20, 30, 40, 50], შეცვალეთ მეორე ელემენტი 25-ით და დაბეჭდეთ განახლებული სია
numbers = [10, 20, 30, 40, 50,]
numbers[1] = 25
print(numbers)

#4) მომხმარებლებს შეაყვანინეთ ინდექსი (0-დან 4-მდე) და დაბეჭდეთ შესაბამისი ელემენტი სიიდან colors = [წითელი, მწვანე, ლურჯი, ყვითელი, იასამნისფერი]
colors = ["red", "green", "blue", "yellow", "purple"]
index = int(input("enter index 0-4:"))
print(colors[index])

#5) შექმენით სია animals = [ძაღლი, კატა, სპილო, ვეფხვი, ლომი], შეცვალეთ ბოლო ელემენტი გემით და დაბეჭდეთ სია
animals = ["dog", "cat", "elepand", "tiger", "lion"]
animals[4] = "ship"
print(animals)

#6) მომხმარებლებს შეაყვანინეთ ინდექსი და ახალი ფერი, შეცვალეთ ამ ინდექსზე არსებული ფერი სიაში colors = [თეთრი, შავი, ნარინჯისფერი, ვარდისფერი] და დაბეჭდეთ განახლებული სია

colors = ["white", "black", "oranges", "vardisferi"]

index = int(input("enter index:"))
new_color = input("new color:")

if 0 <= index < len(colors):
    colors[index] = new_color
print(colors)