# 12) მომხმარებელს შემოაყვანინეთ წინადადება, შემდეგ for ციკლისა და პირობითი განცხადებების საშვალებით დაბეჭდეთ ჯერ ხმოვნების, შემდეგ კი თანხმოვნების რაოდენობა (ხმოვნებად ჩათვალეთ სიმბოლოები: a, e, i, o, u ხოლო სხვა ყველა თანხმოვნად)
vowel = 0
consonant = 0
asoebi = 0
sentence = input("enter a sentence: ")

for asoebi in sentence:
    if asoebi in "aeiou":
        vowel +=1
    elif asoebi in "bcdfghjklmnpqrstvwxyz":
        consonant += 1
print("vowels", vowel)
print('consonants', consonant)
