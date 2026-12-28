narx = input("Mahsulot narxi: ")
yosh = input("Yoshingiz: ")

if narx.isdigit() and yosh.isdigit():
    narx = float(narx)
    yosh = int(yosh)

    if narx < 0:
        print("Narx notogri")
    elif yosh < 0:
        print("Yosh notogri")
    elif yosh < 18:
        yakuniy = narx * 0.90
        print("10% chegirma:", oxirgisi)
    elif yosh <= 60:
        print("Chegirma yo'q:", narx)
    else:
        yakuniy = narx * 0.85
        print("15% chegirma:", oxirgisi)
else:
    print("xato maluot kiritldi")1