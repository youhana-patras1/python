marks = int(input("Enter Your Marks Number: "))
if marks > 100 or marks < 0:
    print("0 se 100 ke darmiya marks likhe.")
elif (marks >= 90):
    print("A Grade")
elif (marks >= 80):
    print("B Grade")
elif (marks >= 70):
    print("C Grade")
elif (marks >= 60):
    print("D Grade")
elif (marks >= 50):
    print("E Grade")
else:
    print("Fail")