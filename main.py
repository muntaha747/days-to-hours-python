# (A)

# calculation_to_units = 24   #---------> THis type of variable is called GLobal variable Type 1 varibale
# name_of_unit = "hours"

# # print (f"20 days are {20*calculation_to_units} {name_of_unit}")
# # print (f"35 days are {30*calculation_to_units}{name_of_unit}")
# # print (f"50 days are {50*calculation_to_units} {name_of_unit}")
# # print (f"110 days are {110*calculation_to_units}{name_of_unit}")
# # we wrote this block of logic before defining the fucntion.

# def days_to_units(num_of_days, custom_message): #-------> Do remember this input parameter inside the function (num_of_days, Custom_Message) are variables to. So that why we have to give their vaule at the end when calling functions.
#     #-------> We gave input parameter to the function. So, we can simply call it in the end. In defining function we gave input parameters.
#     print (f"{num_of_days} days are {num_of_days*calculation_to_units} {name_of_unit}")
#     print (custom_message)

# def scope_check(num_of_days): #----------> Variable type 2 inside the function also called local varibale.
#     my_var = "variable inside function" #--------------> Variable type 3 inside the function called local variable also.
#     print (name_of_unit)
#     print (num_of_days)
#     print (my_var)

# scope_check(20)
# # days_to_units(20, "awesome") # --------------> look we call the function with input parameter 1. Which mean 1 day. In this way we can avoid hardcoding.
# # days_to_units (35, "Looks Good") #---------> we can also call function twice with another input parameters
# # # days_to_units (50, "Looks Good") # --------> if we are providing function with input parameter we. have to call the function with input parameter.
# # # days_to_units (110, "Looks Good")


# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------



# (B) USING FUNCTION IN THE APPLICATION

# calculation_to_units = 24
# name_of_unit = "hours"


# def days_to_units(num_of_days):
#     return f"{num_of_days} days are {num_of_days*calculation_to_units} {name_of_unit}" #So, when we use return, it means that we want to return the value or logic inside the function body. So, thats why we have use the return keyword instead of print

# my_var = days_to_units(35) # Over here we have called the fucntion and stored the value of funtion return logic in this my_var variable.
# print (my_var) #Finally we printed this function stored value in a varibale my_var because we want to print out the fucntion value.
# # This is another way to print the function return value through stoing in variable.


# # input ("Hey, user please enter a number of days and we will convert into hours!\n") # This !\n ------> will tell the user to input from the next line.
# # So we are assigning this user input into variable. So we are storing the value of any input into the variable.
# user_input = input ("Hey, user please enter a number of days and we will convert into hours!\n")




# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------




# (C) USING IF ELSE CONDITIONAL IN OUR APPLICATION.

# calculation_to_units = 24
# name_of_unit = "hours"


# def days_to_units(num_of_days):
#     conditional_check = num_of_days > 0   #----> over here we stored num_of_days > 0 in a variable. in this conditional check we are checking with class boolean true or false.
#     print (type(conditional_check)) #-----> In this we have printed the type of data type function to see on our output terminal.
    
#     if num_of_days > 0:
#         return f"{num_of_days} days are {num_of_days*calculation_to_units} {name_of_unit}"
#     else:
#         return ("you entered a negative value, so conversion will be invalid")


# user_input = input ("Hey, user please enter a number of days and we will convert into hours!\n")
# user_input_number = int(user_input)
# days_to_units (user_input_number)
# calculated_value = days_to_units (user_input_number)
# print (calculated_value)



# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------





# (D.) WE USE TWO SEPARATE FUNCTION AND USED ISDIGIT() FUNCTION HERE TO SAVE OUR APPLICATION.

# calculation_to_units = 24
# name_of_unit = "hours"
# user_input = input ("Hey, user please enter a number of days and we will convert into hours!\n")


# def days_to_units(num_of_days):
#     return f"{num_of_days} days are {num_of_days*calculation_to_units} {name_of_unit}"

# def validate_and_execute():
#     if user_input.isdigit(): # ----> We Use this function .isdigit() because we want to use the user input to put the numbers only. not text to ruin our application.
#         user_input_number = int(user_input)
#         if user_input_number > 0:
#             days_to_units (user_input_number)
#             calculated_value = days_to_units (user_input_number)
#             print (calculated_value)
        
#         elif user_input_number == 0:
#              print ("you have enetred 0 number. Please enter a positive number")

#     else:
#         print ("your input is not a valid number. Please stop ruining our application")

# #So in this we created two fucntions. 1st is for the logic days to the unit and second function is for the validation and execute.

# validate_and_execute()



# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------



# (E.) HERE WE WILL USE TRY AND EXCEPT ON OUR APPLICATION INSTEAD OF USING .ISDIGIT() OR IF OR ELSE.

# calculation_to_units = 24
# name_of_unit = "hours"
# user_input = input ("Hey, user please enter a number of days and we will convert into hours!\n")


# def days_to_units(num_of_days):
#     return f"{num_of_days} days are {num_of_days*calculation_to_units} {name_of_unit}"

# def validate_and_execute():
    
#     try: #------> we can give if, elif and else statements in the logic below in the try function. 
#         user_input_number = int(user_input)
#         if user_input_number > 0:
#             days_to_units (user_input_number)
#             calculated_value = days_to_units (user_input_number)
#             print (calculated_value)
        
#         elif user_input_number == 0:
#              print ("you have enetred 0 number. Please enter a positive number")
        
#         else:
#             print ("The number you entered is invalid. The Negative numbers cannot be used in application")     
            
            
            
#     except ValueError: #------> In this except value we can clearly see that except handle decimal and text inputs.
#         print ("your input is not a valid number. Please stop ruining our application")

# validate_and_execute()


# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


#(F.) In this application we have one clear problem. The problem is we input the the number of days on the terminal and our application. calculates and gives us the values as per the conditionals or error handlings but we want more than that.
#So We will use WHILE LOOPS in our applications.

# calculation_to_units = 24
# name_of_unit = "hours"



# def days_to_units(num_of_days):
#     return f"{num_of_days} days are {num_of_days*calculation_to_units} {name_of_unit}"

# def validate_and_execute():
    
#     try:
#         user_input_number = int(user_input)
#         if user_input_number > 0:
#             days_to_units (user_input_number)
#             calculated_value = days_to_units (user_input_number)
#             print (calculated_value)
        
#         elif user_input_number == 0:
#              print ("you have enetred 0 number. Please enter a positive number")
        
#         else:
#             print ("The number you entered is invalid. The Negative numbers cannot be used in application")     
            
            
            
#     except ValueError:
#         print ("your input is not a valid number. Please stop ruining our application")

# user_input = ""
# while user_input !="exit":   #-------> In this we have converted the while loop exercise. In which we have != "exit"
#     user_input = input ("Hey, user please enter a number of days and we will convert into hours!\n")
#     validate_and_execute()
    


# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


#(G.) calculation_to_units = 24
name_of_unit = "hours"
calculation_to_units = 24
name_of_unit = "hours"


def days_to_units(num_of_days):
    return f"{num_of_days} days are {num_of_days*calculation_to_units} {name_of_unit}"

def validate_and_execute():
    
    try:
        user_input_number = int(num_of_days_element)
        if user_input_number > 0:
            days_to_units (user_input_number)
            calculated_value = days_to_units (user_input_number)
            print (calculated_value)
        
        elif user_input_number == 0:
             print ("you have enetred 0 number. Please enter a positive number")
        
        else:
            print ("The number you entered is invalid. The Negative numbers cannot be used in application")     
            
            
            
    except ValueError:
        print ("your input is not a valid number. Please stop ruining our application")

user_input = ""
while user_input !="exit":   
    user_input = input ("Hey, user please enter a number of days and we will convert into hours!\n")
    
    for num_of_days_element in user_input.split(","):    
        validate_and_execute()
    