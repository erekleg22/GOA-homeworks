# 7) შექმენით პროგრამა რომელიც მომხმარებლისგან მიიღებს რიცხვს, შემდეგ დაადგენს დადებითია, უარყოფითი თუ ნული if-elif-else ის საშვალებით, თუ რიცხვი დადებითია შეამოწმეთ არის თუ არა ლუწი თუ არის დაბეჭდეთ "The number is positive and even." ხოლო სხვა შემთხვევაში დაბეჭდეთ "The number is positive and odd."

i = int(input('enter number: '))
if  i > 0:
    if i % 2 == 0:
        print("number is positive and even")
    else:
        print('number is positive and odd')
elif i < 0:
    print('number is negative')
else:
    print("number is zero")

