a = float(input("Birinchi tomon: "))
b = float(input("Ikkinchi tomon: "))
c = float(input("Uchinchi tomon: "))

if a > 0 and b > 0 and c > 0:
    if a + b > c and a + c > b and b + c > a:
        print("Uchburchak hosil qilish mumkin!")
    else:
        print("Uchburchak hosil qilib bo'lmaydi!")
else:
    print("Tomonlar musbat bo'lishi kerak!")