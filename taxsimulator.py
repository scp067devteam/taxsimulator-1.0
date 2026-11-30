import random

money = 52
govmoney = 0
tax = random.randint(100000, 99999999)
evadechance = random.randint(0, 1)

if money == 52:
    money = 999999999
else:
    money = -9999999

if money > 15000 and evadechance == 1:
    money = money - tax
    govmoney = tax
    print("do not forget about taxes")
    print(money)
    print(govmoney)
else:
    print("police is here you under arrest")
    print("your jail time = 9999999 years ")

