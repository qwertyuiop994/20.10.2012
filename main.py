# # Pythonda arifmetik operatorlar mavzusidan algoritmik masalalar
# # 1-masala
# a = int(input("Birinchi sonni kiriting: "))
# b = int(input("Ikkinchi sonni kiriting: "))
# summa = a + b
# print("Yig'indisi:", summa)

# # 2-masala
# l = float(input("To‘rtburchakning uzunligini kiriting (l): "))
# w = float(input("To‘rtburchakning enini kiriting (w): "))
# area = l * w
# print("To‘rtburchakning yuzasi:", area)

# # 3-masala
# a = int(input("Birinchi sonni kiriting: "))
# b = int(input("Ikkinchi sonni kiriting: "))
# c = int(input("Uchinchi sonni kiroting: "))
# average = (a + b + c) / 3
# print(f"O'rta arifmetigi: {average}")

# # 4-masala
# a = int(input("Birinchi sonni kiriting: "))
# b = int(input("Ikkinchi sonni kiriting: "))
# perimetri = 2 * (a + b)
# print(f"To'rtburchakning perimetri: {perimetri}")

# # 5-masala
# h = int(input("Birinchi sonni kiriting: "))
# m = int(input("Ikkinchi sonni kiriting: "))
# total_min = h * 60 + m
# print(f"Soatning aylanishi: {total_min}")

# # 6-masala
# usd = int(input("Birinchi sonni kiriting: "))
# sum = usd * 12000
# print(f"Som: {sum}")

# # 7-masala
# a = int(input("Birinchi sonni kiriting: "))
# b = int(input("Ikkinchi sonni kiriting: "))
# diff = abs(a - b)
# print(f" Ikki son farqi (modul): {diff}")

# # 8-masala
# x = int(input("Birinchi sonni kiriting: "))
# n = int(input("Ikkinchi sonni kiriting: "))
# power = x ** n
# print(f" Darajaga ko‘tarish: {power}")

# # 9-masala
# a = int(input("Birinchi sonni kiriting: "))
# b = int(input("Ikkinchi sonni kiriting: "))
# quotient = a // b
# print(f"Bo‘linma va qoldiq: {quotient}")

# # 10-masala
# a = int(input("Birinchi sonni kiriting: "))
# b = int(input("Ikkinchi sonni kiriting: "))
# a, b = b, a
# print(f"almashtirish: {a,b}")

# II. Hayotiy muammolar
# 1-masala
# total_rent = int(input("Uy ijarasi narxi: "))
# n = int(input("Oylar soni: "))
# time = total_rent / n
# print(f"Har oy siz {time} so'm to'lashingiz kerak")

# # 2-masala
# d = int((input("Masofa km ni kiriting: ")))
# v = int((input("Tezlikni km/soat ni kiriting: ")))
# time = d / v
# print(f"Bosib o'tilgan vaqt: {time}")


# # 3-masala
# seats = int(input("Chiptalar soni: "))
# passengers = int(input("Yo'lovchilar soni: "))
# per_person = seats // passengers
# left = seats % passengers
# print(f"Har bir yo'lovchiga: {per_person} ta chipta to'g'ri keladi")
# print(f"Ortiqcha chipta: {left}")


# # 4-masala
# consumption = int(input("Litirni kiriting: "))
# d = int(input("Msofani kiriting: "))
# fuel = consumption * d / 100
# print(f"Sarf qilingan yoqilg'i miqdori: {fuel}")


# # 5-masala
# salary = int(input("Maoshingizni kiriting: "))
# net = salary * (1-0.12)
# print(f"Netto maoshi: {net}")

# # 6-masala
# amount = int(input("Hisob kitob narxi :"))
# days = int(input("Har kechikkan kun uchun 0.1% jarima: "))
# penalty = amount * 0.001 * days
# total = amount + penalty
# print(f"Jami to'lov: {total}")

##7-Masala:
# price = int(input("Mahsulot narxi: "))
# discount = int(input("Chegirma(%) kiriting:"))
# paid = price * (1 - discount / 100)
# print(f"To'lanadigan summa:{paid}")

##8-Masala:
# P = int(input("Asos kiriting:"))
# r = int(input("Foiz stavkasi: "))
# t = int(input("Yillar: "))
# tinterest = P * r / 100 * t
# print(f"Jami summa : {tinterest}")

##9-Masala:
# base_qty = int(input("Asosiy miqdor grammda: "))
# people = int(input("Kishilar soni: "))
# per_person = base_qty / 4
# needed = per_person * people
# print(f"Asosiy miqdor grammda: {base_qty} ga teng ,Kishilar soni: {needed} ga teng")

##10-Masala:
# bill = int(input("Hisob kitob summasi :"))
# tip = bill * 0.10
# total = bill + tip
# print(f"Tip : {tip}, Jami to'lov: {total}")
