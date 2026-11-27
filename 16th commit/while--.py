# 9) შექმენით პროგრამა რომელშიც მომხმარებელმა უნდა შეიყვანოს რიცხვები, სანამ უარყოფითს არ შეიყვანს. დაბეჭდეთ შეყვანილი ლუწი და კენტი რიცხვების რაოდენობა გამოიყენეთ პირობითი განცხადებები
even = 0
odd = 0
num = 0 

i = int(input("enter number: "))
while i >= 0:
    if i % 2 == 0:
        even += i
    else:
        odd += 1
    i = int(input('enter number: '))
print("count of even numbers: ",  even)
print("count of odd numbers: ", odd)
