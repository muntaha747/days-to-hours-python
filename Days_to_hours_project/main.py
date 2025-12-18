calculation_to_units = 24
name_of_unit = "hours"

def days_to_unit(num_of_days):
    return f"{num_of_days} days are {num_of_days * calculation_to_units} {name_of_unit}"

def validate_and_execute():
    try:
        user_input_number = int(num_of_days_element)

        if user_input_number > 0:
            calculated_value = days_to_unit(user_input_number)
            print(calculated_value)

        elif user_input_number == 0:
            print("You have entered Zero. It is inavlid input")
            
        elif user_input_number < 0:
            print ("Your input is negative numbe. Invalid code")
            
    
    except:
        print("You have entered an invalid code")

user_input = ""
while user_input != "exit":
    user_input = input("Hey user enter a number of days as a comma separated and we will provide you the days into hours!\n")
    list_of_days = (user_input.split(", ")) #--------> we have stored list in variable.
    print (set(list_of_days))
    print (type(set(list_of_days)))
    
    
    for num_of_days_element in set(user_input.split(", ")):
       
        validate_and_execute()  
    
    