
gender = input("Gender(male/female): ").lower()
weight = float(input("enter the weight(kg):"))
height = float(input("enter the height(cm): "))
age = int(input("enter the Age (years):"))

if gender == "male":
    BMR = (10 * weight) + (6.25 * height) -( 5 * age) + 5
elif gender == "female":
    BMR = (10 * weight) + (6.25 * height) -(5 * age) - 161

else:
    BMR = 0
    print("Invalid gender input!")

if BMR != 0:
    print("your BMR is:",round(BMR,2),"calories/day")
