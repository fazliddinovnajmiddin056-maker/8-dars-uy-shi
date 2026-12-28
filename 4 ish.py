email = input("Email kiriting: ")

if email == email.strip() and "@" in email and (email.endswith(".com") or email.endswith(".uz")):
    print("Email togri!")
else:
    print("Email notgri!")