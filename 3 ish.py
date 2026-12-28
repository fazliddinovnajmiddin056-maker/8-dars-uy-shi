username = input("Username: ")
password = input("Password: ")


if username == "admin" and password == "admin123":
    print("Admin panelga xush kelibsiz!")
elif username == "student" and password == "12345":
    print("O'quvchi kabinetiga xush kelibsi")
elif username == "" or password == "":
    print("boshliqlarniin to'ldiring")
else:
    print("Login yoki parol noto'g'ri!")