# calculation_to_units = 24
# name_of_unit = "hours"

def days_to_unit(num_of_days, conversion_unit):
    if conversion_unit == "hours":
        return f"{num_of_days} days are {num_of_days * 24} hours"
    elif conversion_unit == "minutes":
        return f"{num_of_days} days are {num_of_days * 24 * 60} minutes"
    else:
        print ("unsupported unit")
def validate_and_execute():
    try:
        user_input_number = int(days_to_unit_dictionary["days"])

        if user_input_number > 0:
            calculated_value = days_to_unit(user_input_number, days_to_unit_dictionary["unit"])
            print(calculated_value)

        elif user_input_number == 0:
            print("You have entered Zero. It is inavlid input")
            
        elif user_input_number < 0:
            print ("Your input is negative numbe. Invalid code")
            
    
    except:
        print("You have entered an invalid code")

user_input = ""
while user_input != "exit":
    user_input = input("Hey user enter a number of days and conversion unit!\n")
    days_and_unit = (user_input.split(":")) #--------> we have stored list in variable.
    print (days_and_unit)
    days_to_unit_dictionary = {"days": days_and_unit[0], "unit":"days_and_unit[1]"}
    print (days_to_unit_dictionary)
    validate_and_execute()
    
    # for num_of_days_element in set(user_input.split(", ")):
    
# """ Built in functions we used in this Project.
# print ()
# input()
# set()
# int()
# type()
# we also used a function which will be directly on the value "2,3".split()
# .isdigit()"""


