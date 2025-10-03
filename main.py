from Hatchery import Hatchery

def prompt_integer(message):
    """
    Prompts the user to enter an integer value, validates the input, 
    and ensures only a valid integer is returned.

    Parameters:
    ----------
    message : str
        The prompt message displayed to the user.

    Returns:
    -------
    int
        The validated integer entered by the user.

    """
    final_value = None
    while final_value is None:
        try:
            value_as_string = input(message)
            # See if we can cast to a number
            final_value = int(value_as_string)
        except ValueError as e:
            print(f"    Invalid integer {value_as_string}: Please enter a valid integer.")
            pass
    return final_value

def prompt_integer_range(message, min_value, max_value):
    """
    Prompts the user to enter an integer value within a specified range.

    Parameters:
    ----------
    message : str
        The prompt message displayed to the user.
    min_value : int
        The minimum allowed value (inclusive).
    max_value : int
        The maximum allowed value (inclusive).

    Returns:
    -------
    int
        The validated integer entered by the user that falls within the specified range.
    """
    final_value = None
    while final_value is None:
        # See if ranges are correct
        value = prompt_integer(message)
        if value >= min_value and value <= max_value:
            final_value = value
        else:
            print(f"    Invalid range {value}: Please enter a value between [{min_value}, {max_value}]")
    return final_value

def prompt_string_choice(message, valid_choices):
    """
    Prompts the user to input a string from a predefined list of valid choices.

    Parameters:
    ----------
    message : str
        The prompt message displayed to the user.
    valid_choices : list of str
        A list of valid string options that the user can choose from.

    Returns:
    -------
    str
        The validated string input provided by the user that is in the list of valid choices.
    """
    while True:
        value = input(message).strip()
        if value in valid_choices:
            return value
        else:
            print(f"Invalid choice '{value}'. Please choose from: {', '.join(valid_choices)}")

def prompt_string_exclusion(message, invalid_choices):
    """
    Prompts the user to input a string that is NOT part of a predefined list of invalid choices.

    Parameters:
    ----------
    message : str
        The prompt message displayed to the user.
    invalid_choices : list of str
        A list of invalid string options that the user cannot choose from.

    Returns:
    -------
    str
        The validated string input provided by the user that is not in the list of invalid choices.
    """
    while True:
        value = input(message).strip()
        if value not in invalid_choices:
            return value
        else:
            print(f"Invalid choice '{value}'. Please do not choose from: {', '.join(invalid_choices)}")
            
def main():
    """
    Simulates a multi-quarter fish hatchery management system.
    
    In each quarter, the user can:
    1. Hire or fire technicians, including assigning specializations.
    2. Sell fish while adhering to constraints like demand, labour, and supplies.
    3. Pay technicians, fixed costs, and warehouse costs.
    4. Restock warehouse supplies and reset technicians' available labour.
    5. Monitor the hatchery's financial and operational status.
    
    If cash runs out, the hatchery goes bankrupt, ending the simulation.
   """
    hatchery = Hatchery()
    
    # Allow user to pick number of quarters
    quarter_message =  "Pick number of quarters to run the simulation: "
    quarters = prompt_integer_range(quarter_message, 1, 100)
    
    # Loop through each quarter
    for quarter in range(quarters):
        print(f"SIMULATING QUARTER {quarter + 1}")
        print("To add enter positive, to remove enter negative, no change enter 0. ")
        
        # Prompt the manager to add/remove technicians at beginning of the quarter. 
        print("Hiring/Firing Technicians")
        technician_message = "Enter number of technicians to add/remove: "
        technician_diff = prompt_integer_range(technician_message,
                                               min_value = -len(hatchery.technicians) + 1, #must have at least 1 technician
                                               max_value = 5) #can only hire a maximum of 5 technicians
        
        if technician_diff > 0:
            #hiring new technicians
            for i in range(technician_diff):
                #Get the names of current technicians to avoid duplicates
                technician_names = []
                for technician in hatchery.technicians:
                    technician_names.append(technician.name)
                
                #Prompt for a new technician's name, ensuring it is not a duplicate       
                name_message = "Enter new technician name: "
                new_technician_name = prompt_string_exclusion(name_message, technician_names)
                
                #Prompt to determine if the technician has a specialty
                specialty_message1 = ("Does the technician have a specialty? For no enter: 0, for yes enter: 1\n")
                specialty_boolean = prompt_integer_range(specialty_message1, 0, 1)
                if specialty_boolean == 0:
                    specialty = None #No specialty assigned
                else:
                    # Prompt for the fish type the technician specializes in
                    specialty_message2 = "Which fish does the technician specialise in?"
                    fish_names = []
                    for fish_name in hatchery.fish_inventory:
                        fish_names.append(fish_name)

                    specialty = prompt_string_choice(specialty_message2, fish_names)
                
                # Add the new technician with or without a specialty
                hatchery.add_technician(new_technician_name, specialty)
                
        elif technician_diff < 0:
            # Removing technicians if technician_diff is negative
            hatchery.remove_technicians(-technician_diff)
            
            
        # Prompt the manager for how much of each fish type to sell, ensuring it can be done with constraints. 
        print("Selling Fish")
 
        for fish_name, fish in hatchery.fish_inventory.items():
            can_sell = False
            
            #Loop until a valid sell quantity is entered that satisfies all constraints
            while can_sell == False:
                message = f"Fish: {fish.name}, demand: {fish.demand}, enter quantity to sell: "
                quantity_to_sell = prompt_integer(message)
                required_days = quantity_to_sell * fish.maintanence_time
                
                #Calculate the resources required to sell the specified quantity
                required_fertilizer = quantity_to_sell * fish.fertilizer
                required_feed = quantity_to_sell * fish.feed
                required_salt = quantity_to_sell * fish.salt
                
                #Check the available labour (specialized and unspecialized)
                available_days_for_fish = hatchery.effective_specialised_available_days(fish_name) + hatchery.effective_unspecialised_available_days(fish_name)
                
                #Check demand constraints
                can_sell = True
                if quantity_to_sell > fish.demand:
                    print("Insufficient Demand")
                    can_sell = False
               
                #Check labour constraints
                if available_days_for_fish < required_days:
                    print("Insufficient Labour")
                    print(f"Required: {required_days} unspecialised days, available: {hatchery.effective_unspecialised_available_days(fish_name)} unspecialised days")
                    print(f"OR Required: {required_days * 2/3} specialised days, available: {hatchery.effective_specialised_available_days(fish_name)} specialised days")
                    can_sell = False
                
                #Check supply constraints
                if hatchery.total_fertilizer() < required_fertilizer:
                    can_sell = False
                    print(f"Insufficient fertilizer - required: {required_fertilizer} litres, available: {hatchery.total_fertilizer()} litres")
                
                if hatchery.total_feed() < required_feed:
                    can_sell = False
                    print(f"Insufficient feed - required: {required_feed} kg, available: {hatchery.total_feed()} kg")
                
                if hatchery.total_salt() < required_salt:
                    can_sell = False
                    print(f"Insufficient salt - required: {required_salt} kg, available: {hatchery.total_salt()} kg")
                
                #Proceed with the sale if all constraints are satisfied
                if can_sell == True:
                    hatchery.sell_fish(fish, quantity_to_sell)
                    

        # Pay the technicians from cash 
        hatchery.pay_technicians()

        # Pay fixed costs
        hatchery.pay_fixed_cost()


        # Pay supply costs from cash 
        hatchery.pay_warehouse_costs()
        
  
        # Apply the depreciation to the warehouses
        hatchery.apply_depreciation()
        
        
                
        # Prompt the manager to select a vendor to purchase supplies from.
        print("Restocking Warehouse")
        vendor_message = "Choose vendor (1 for Slippery Lakes, 2 for Scaly Wholesaler): "
        vendor_choice = prompt_integer_range(vendor_message,
                                             min_value = 1,
                                             max_value = 2)

        # Purchase supplies from the supplier so that the pantry is fully replenished. 
        hatchery.restock_warehouse(vendor_choice) #this automatically removes cash from cash balance
        hatchery.reset_technicians()
        
        
        # Display number of technicians, the technician’s names, number of supplies in each warehouse. 
        print("Displaying Hatchery Status")
        hatchery.display_status()
        
        # If there is not enough cash, then the hatchery goes bankrupt
        if hatchery.cash_balance <= 0:
            print("THE HATCHERY HAS GONE BANKRUPT :(")
            break
        
        print(f"END OF QUARTER {quarter + 1}")
    print("SIMULATION COMPLETE")
    
    
if __name__ == "__main__":
    main()    
    
    

    
    
    
    
    
    
    
    
    
    
    
    