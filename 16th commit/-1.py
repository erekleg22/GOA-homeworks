# 11) მომხმარებელმა უნდა შეიყვანოს რიცხვები, სანამ -1-ს არ შეიყვანს. საბოლოოდ გამოიანგარიშოს შეყვანილი რიცხვების საშუალო
total = 0
count = 0
num = int(input("enter number:"))
while num != -1:
    total += num
    count +=1
    num = int(input("enter number:"))

if count != -1:
    print ("average: ", total / count)
else:
    print('no numbers')
