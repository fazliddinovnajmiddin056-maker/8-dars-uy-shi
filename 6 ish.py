telefon = input("Telefon raqamni kiritng: ")

if telefon.startswith("+998") and len(telefon) == 13 and telefon[1:].isdigit():
    print("raqam togri")
else:
    print("raqam notogri")