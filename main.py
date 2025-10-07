# # 1-masala
# import math
#
# # pow - x sonini y darajaga oshiradi.
# print(math.pow(2,3))
#
# # sqrt - Soning kvadrat ildizini hisoblash.
# print(math.sqrt(16))

# 2-masala
son1 = int(input("Birinchi soni kiriting: "))
son2 = int(input("Ikinchi sonni kiriting: "))
belgi = input("Belgini kiriting(+,-,*,/,**): ")

if belgi == "+":
    yigindi = son1 + son2
    print(f"Yig'indi: {yigindi}")
elif belgi == "-":
    ayirma = son1 - son2
    print(f"Ayirma: {ayirma}")
elif belgi == "*":
    kopaytirish = son1 * son2
    print(f"kopaytirish: {kopaytirish}")
elif belgi == "/":
    bolish = son1 / son2
    print(f"bolish: {bolish}")
elif belgi == "**":
    daraja = son1 ** son2
    print(f"{son1} sonning {son2}- darajasi: {daraja}- ga teng! ")

else:
    print(f"qiymat xato kiritildi!")