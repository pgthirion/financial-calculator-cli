# importing of the math library
import math

# Information before proceeding

print("investment - to calculate the amount of interest you'll earn on your investment")
print("bond - to calculate the amount you'll have to pay on a home loan")
selection = input("Enter either 'investment' or 'bond' from the menu above to proceed: ")

# Algorithim based on selected type of calculation
# Use of .lower to make the selection case insensitive

# Bond calculations:

if selection.lower() == "bond":
    present_value = float(input("Please enter the present value of the property (ZAR): "))
    interest_rate = (float(input("Please enter the interest rate (dont type the % with ex. 8% = 8): ")) / 100)
    repayment_dur = float(input("Please enter the number of months you will be repaying the bond: "))     
    repayment = (interest_rate * present_value)/(1 - (1 + interest_rate)**(-repayment_dur))
    print(f"You will have to repay R {round(repayment,2)} each month.")


# Ivestment calculations:

elif selection.lower() == "investment":
    deposit_amount = float(input("Please enter the amount of money you will be depositing (ZAR): "))
    interest_rate = (float(input("Please enter the interest rate (dont type the % with ex. 8% = 8): ")) / 100)
    investment_dur = float(input("Please enter the number of years you will be investing: "))
    interest_type = input("Please enter the type of interest you will be using 'simple' or 'compound': ")

    if interest_type.lower() == "simple":
        total_amount = deposit_amount * (1 + interest_rate*investment_dur)
        print(f"Your investment will be worth R {round(total_amount,2)}")
    
    elif interest_type.lower() == "compound":
        total_amount = deposit_amount * math.pow((1+interest_rate), investment_dur)
        print(f"Your investment will be worth R {round(total_amount,2)}")
    
    else:
        print("Error! Please enter the type of interest you will be using 'simple' or 'compound': ")

 # Error message:

else:
    print("Error! Please enter either 'investment' or 'bond'.")

#fin