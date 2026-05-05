# Ev tapsirigi 1

correct_username = "admin"
correct_password = 12345

username = input("Istifadeci adi daxil edin  :")
password = int(input("Sifrenizi  daxil edin : "))

if username == correct_username:
    if password == correct_password:
        print("Sisteme xos geldiniz")
    else:
        print("Sifre yalnisdir")
else:
    print("Istifadeci adi yalnisdir")

# Ev tapsirigi 2

mehsul_qiymeti = float(input("Mehsulun qiymetin daxil edin : "))

if mehsul_qiymeti >= 100:
    endirim_faizi = 20
    print("Endirim tetbiq olndu (20%)")
else:
    endirim_faizi = 5
    print("(5%)  endirim tetbiq olundu")

endirim_mebleg = mehsul_qiymeti * endirim_faizi /10
yekun =  mehsul_qiymeti - endirim_mebleg

print(f"Qiymet : {mehsul_qiymeti}")
print(f"Esas qiymet : {mehsul_qiymeti}")
print(f"Endirim faizi : {endirim_faizi}20%")
print(f"Endirim meblegi : {endirim_mebleg}")
print(f"Yekun qiymet : {yekun}")

#  Ev tapsirigi 3
hefte = int(input("Heftenin gunlerin daxil edin : "))

match hefte:
    case 1:
        print("Bazar ertesi")
    case 2:
        print("Cersenbe axsami")
    case 3:
        print("Cersenbe")
    case 4:
        print("Cume axsami")
    case 5:
        print("Cume")
    case 6:
        print("Senbe")
    case 7:
        print("Bazar")

# Ev tapsirigi 4

eded1 = int(input("Bir eded daxil edin : "))
eded2 = int(input("Bir eded daha daxil edin : "))
emeliyat = input("Emeliyat sec ( + , - , / , *)")
if  emeliyat == "+":
    netice = eded1 + eded2
    print(f"Netice : {netice}")
elif emeliyat == "-":
    netice = eded1 - eded2
    print(f"Netice : {netice}")
elif emeliyat == "/":
    netice = eded1 / eded2
    print(f"Netice : {netice}")
elif emeliyat == "*":
    netice = eded1 * eded2
    print(f"Netice : {netice}")

# Ev tapsirgi 5

ceki = float(input("Cekini daxil edin(kq)  : "))
boy = float(input("Boyunuzu daxil edin(metre)  : "))


bmi =  ceki / (boy ** 2)

if bmi <18.5:
    print("Ceki azligi var")
elif 18.5 < 24.9:
    print("Normal ceki")
elif 24.9 < 29.9:
    print("Artiq ceki")
else:
    print("30 dan yuxari piylenmedir")

print(f"Ceki :  {ceki}")
print(f"Boy : {boy}")
print(f"BMI : {bmi}")
print("Normal ceki")
print(round(bmi,2))

# Ev tapsirigi 6
aylar = int(input("Ay daxil edin  : "))

if aylar == 12 or month == 1 or month == 2:
    print("Qis")
elif aylar == 3 == 4 == 5:
    print("Yaz")
elif aylar == 6 == 7 == 8:
    print("Yay")
elif aylar == 9 == 10 == 11:
    print("Payiz")