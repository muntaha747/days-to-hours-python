calculation_to_unit = 24
name_of_unit = "hours"


def days_to_unit(num_of_days):
    return (f"{num_of_days} days are {num_of_days*calculation_to_unit} {name_of_unit}")


def validate_and_execute(user_input):
    
    if user_input .isdigit():
        user_input_number = int(user_input)
        
        if user_input_number > 0:
            calculated_value = days_to_unit(user_input_number)
            print (calculated_value)
    
        elif user_input == 0:
            print ("You have entered 0 on the terminal. Please input positive number")
        
    else:
        print ("Invalid input")


user_input = "" 
while user_input != "exit":
        user_input = input ("Hey, user enter a number and we will convert into hours!\n")
        if user_input != "exit":
             validate_and_execute(user_input)
             
        elif "," in user_input:   
            for number_of_element_days in user_input.split(","):
                    validate_and_execute(number_of_element_days)
                    
        else:
            validate_and_execute(user_input)
            
            
    
                