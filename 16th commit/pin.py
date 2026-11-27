# 10) მომხმარებელს 3 მცდელობა აქვს სწორი PIN კოდის შეყვანისთვის. თუ შეიყვანს სწორად, დაიბეჭდება "Access Granted", სხვა შემთხვევაში "Access Denied" გამოიყენეთ პირობითი განცხადებები
attempts = 0
pin_code = "1234"
entered_pin = ''
while attempts <= 3:
    entered_pin = input("pin code: ")
    attempts += 1
    if entered_pin == pin_code:
        print("access granted")
    else:
        print("access denied")
