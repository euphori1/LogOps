#a = 18
#b = 16
#from operator import truediv

# ==. !=, >, <, >=, <=
# take 2 things and return True or False

#print(a>b)

# logical operators
#not:reverses the boolean value. So true becomes false
# or false becomes true
#is_raining = False
#print(not is_raining)
#is_raining = bool (input("Is raining?: Leave blank for False. Type something for True"))

#print(f"Is it raining: {not is_raining}?")

# and operators

#print (f"is it not raining:
#is_raining = True
#ia_sunny = True

#is_rainbow = is_raining and ia_sunny

# [ and] truth table (a and b)
#          a      b     result
#           T      T      T
#            T      F      F
#             F      T      F
#              F      F      F
#sort of like multiplying where 1 is T and 0 is F


#or operator works on 2 boolean values.
#over_18 =False
#has_good_grades = True
#discount = over_18 or has_good_grades
#print(discount)
#[or] truth table (a or b)
#        a     b      result
#        T      T       T
#         T      F       T
#          F      T       T
#           F       F      F


# age =  int(input("What is your age?"))
#
# if age ==16:
#     print("You are exactly 16 years old.")
# else:
#     print("You are not exactly 16 years old.")
#
#     favorite_color = input("Enter favorite color")
#     if favorite_color == "purple":
#         print("Your favorite color is purple")
#     else:
#         print("Your favorite color is not purple")
#
#     grade=int(input("Enter your grade"))
#     if grade != 90:
#         print ("You don't have a 90.")
#     else:
#         print("You have a 90.")
#
#     temperature = int(input("Enter the temperature"))
#     if temperature > 70:
#         print("Its warm outside!")
#     else:
#         print("Its cool outside!")
#         # ==    !=            >                  <
#         #equal, not equal, greater than, less than
#         #>=                                 <=
#         #greater than or equal to,         less than or equal to
#         if age >= 18:
#             print("You can vote")
#         else:
#             print("You cannot vote")
#
#             is_sunny =False
#             if not is_sunny:
#                 print("It is not sunny.")
#             else:
#                 print("It is sunny.")
#                 # and only gives true if all are true
#                 is_sunny = True
#                 is_rainy = False
#                 if is_sunny and is_rainy:
#                     print("There is a rainbow")
#                 else:
#                     print("There is no rainbow")
#
#                     #or will give true if any are true or both.
#                     # false only if both are false
#                     is_holiday = True
#                     is_weekend = False
#                     if is_holiday or is_weekend:
#                         print("we do not have school")
#                     else:
#                         print("We have school")

# SELF-GUIDED COMPONENT (20 minutes - Independent work)

print("CHALLENGE 1: GRADE CALCULATOR")
print("-" * 40)
print("Create a program that determines letter grades based on a numerical score.")
print("Grading Scale:")
print("  A: 90 or above")
print("  B: 80-89")
print("  C: 70-79")
print("  F: below 70")
print()
grade = int(input("Enter a grade: "))
if grade >= 90:
    print("Grade is A")
else:
    if grade >= 80:
        print("Grade is B")
    else:
        if grade >= 70:
            print("Grade is C")
        else:
            if grade >= 60:
                print("Grade is F")
# TODO: Create a variable called 'grade' and assign it a number (try 85 first)
# TODO: Write an if statement to check if grade >= 90, print "You got an A!"
# TODO: Add an else statement
# TODO: Inside the else, write another if to check if grade >= 80, print "You got a B!"
# TODO: Add another else statement
# TODO: Inside that else, write another if to check if grade >= 70, print "You got a C!"
# TODO: Add a final else statement that prints "You got an F."
# TODO: Test your code with different grade values: 95, 83, 76, 65

print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
weather = int(input("Enter a weather: "))
if weather <= 43:
    print("Wear a jacket, scarf, and hat.")
else:
    if weather >= 78:
print("Dress in shorts, and slides")
Weather = int(input("Enter a weather:80 "))
is_raining = True
is_snowing = False
if is_raining:
    print("Its raining.")
    if is_snowing and is_raining:
        print("It is not hot.")
        if is_snowing:
    print("It is not 80.")
    if is_raining:
        print("It is not raining or snowing.")

# TODO: Create a variable called 'temperature' and assign it a number (try 80 first)
# TODO: Create a variable called 'is_raining' and assign it True or False
# TODO: Create a variable called 'is_snowing' and assign it True or False
# TODO: Write an if statement using 'and' and 'not': if temperature > 75 and not is_raining
# TODO: Inside the if, print "Wear shorts and a t-shirt!"
# TODO: Add an else statement
# TODO: Inside the else, write another if using 'or': if temperature <= 32 or is_snowing
# TODO: Inside that if, print "Wear a heavy coat and boots!"
# TODO: Add a final else that prints "Dress comfortably!"
# TODO: Test with different values:
#       Try: temp=80, raining=False, snowing=False
#       Try: temp=25, raining=False, snowing=True
#       Try: temp=60, raining=True, snowing=False

print("=" * 80)
print("SUBMISSION CHECKLIST:")
print("□ Challenge 1 (Grade Calculator) completed and tested with multiple values")
print("□ Challenge 2 (Weather Advisor) completed and tested with multiple scenarios")
print("□ All TODO comments have been replaced with working code")
print("□ Code runs without errors")
print("□ Output makes sense for the given inputs")
print("=" * 80)

print("Great work learning about comparison and logical operators!")
print("Remember: == (equal), != (not equal), <, >, <=, >=")
print("Remember: and (both true), or (at least one true), not (opposite)")
