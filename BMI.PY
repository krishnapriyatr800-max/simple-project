
name = input("enter student name: ")
gender = input("enter your gender(male/female): ").strip().lower()
age = int(input("enter your age: "))
weight = float(input("enter your weight  kilogram: "))
height = float(input("enter  your weight  meters: "))

BMI = weight / (height ** 2)

print(F"{BMI:.2f}")

if BMI < 18.5:
    print("you are under weight:")
elif 18.5 <= BMI < 25:
    print("you have a normal weight:")
elif 25 <= BMI < 30:
    print("you are overweight:" )
else:
    print("you are obuse:") 


