yosh = input("Yoshni kiriting: ")
kun = input("Haftaning kuni kiriting: ").lower()

if yosh.isdigit():
    yosh = int(yosh)

    if yosh <= 6:
        narx = 0
    elif yosh <= 17:
        narx = 15000
    elif yosh <= 25:
        narx = 25000
    elif yosh <= 60:
        narx = 35000
    else:
        narx = 20000

    if kun == "yakshanba":
        narx = narx * 0.8

    print("Chipta narxi:", narx, "som")
else:
    print("Yosh notogri kiritildi!")