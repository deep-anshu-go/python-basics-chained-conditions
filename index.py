age = 20
citizen = True

if age >= 18 and citizen:
    print("You are eligible to vote. ✅")

elif age >= 18 and not citizen:
    print("You must be citizen to vote 🪪")


else:
    print("You are not eligible to vote 🛑")