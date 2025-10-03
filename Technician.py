class Technician:
    """
    Represents a technician working in the hatchery.

    Each technician has:
    - A name.
    - A weekly rate of 500 units.
    - A quarterly salary calculated as 12 weeks of work.
    - A specialty in a specific fish type (optional).
    - A maximum of 45 available days per quarter to contribute to fish maintenance or sales.
    """

    def __init__(self, name, specialty):
        """
        Initializes a Technician object.

        Parameters:
        ----------
        name : str
            The name of the technician.
        specialty : str or None
            The fish type the technician specializes in. If None, the technician has no specialty.
        """
        self.name = name  #Technician's name
        self.weekly_rate = 500  #Weekly pay for the technician
        self.quarterly_salary = self.weekly_rate * 12  # Total salary for a 12-week quarter
        self.specialty = specialty  # Fish type the technician specializes in (if any)
        
        #Each technician has 45 available labour days per quarter (9 weeks * 5 days)
        self.available_days = 45

    def deduct_days(self, required_days, specialty_boolean):
        """
        Deducts labour days from the technician based on the task requirements.

        Parameters:
        ----------
        required_days : float
            The number of days required for a task.
        specialty_boolean : bool
            If True, the task matches the technician's specialty (efficiency factor applies).
            If False, the task does not match the specialty (normal deduction applies).

        Returns:
        -------
        float
            The remaining (non-deducted) days if the technician couldn't fully fulfill the requirement.
        """
        if specialty_boolean:
            #If specialized, the technician works more efficiently (2/3 of the required time)
            effective_required_days = required_days * (2 / 3)
        else:
            #If not specialized, deduct days at a normal rate
            effective_required_days = required_days

        if self.available_days >= effective_required_days:
            #Technician has enough days to fully meet the requirement
            self.available_days -= effective_required_days
            return 0  # No remaining days to fulfill
        else:
            #Technician can only partially meet the requirement
            non_deducted_days = effective_required_days - self.available_days
            self.available_days = 0  # Use up all available days
            #Convert remaining days back to the effective scale if specialized
            return non_deducted_days * (3 / 2) if specialty_boolean else non_deducted_days

    def reset_available_days(self):
        """
        Resets the technician's available days to the maximum of 45 for a new quarter.
        """
        self.available_days = 45
