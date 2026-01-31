name = input("Student Name: ")
m, s, e = float(input("Maths: ")), float(input("Science: ")), float(input("English: "))

if m < 0 or m > 100 or s < 0 or s > 100 or e < 0 or e > 100:
    print("Invalid marks entered")
else:
    total = m + s + e
    avg = total / 3

    if m < 40 or s < 40 or e < 40:
        print(f"Name: {name}\nTotal: {total}\nAvg: {avg:.2f}%\nStatus: Fail")
    else:
        grade = "A" if avg >= 75 else "B" if avg >= 60 else "C"
        print(f"Name: {name}\nTotal: {total}\nAvg: {avg:.2f}%\nStatus: Pass\nGrade: {grade}")