from Technician import Technician
from Fish import Fish
from Warehouse import Warehouse
from Vendors import Vendors
import math

class Hatchery:
    """
    A class representing a hatchery, managing its technicians, fish inventory, 
    warehouse supplies, and financial operations.
    """

    def __init__(self, initial_cash=10000):
        """
        Initialize the hatchery with initial cash, technicians, fish inventory, 
        warehouse, and vendors.
        """
        self.cash_balance = initial_cash  # Starting cash balance
        self.technicians = []  # List of technician objects

        #Dictionary mapping fish names to Fish objects
        self.fish_inventory = {
            "Clef Fins": Fish("Clef Fins", 0.1, 12, 2, 2.0, 25, 250),
            "Timapni Snapper": Fish("Timapni Snapper", 0.05, 9, 2, 1.0, 10, 350),
            "Andalusian Brim": Fish("Andalusian Brim", 0.09, 6, 2, 0.5, 15, 250),
            "Plagal Cod": Fish("Plagal Cod", 0.1, 10, 2, 2.0, 20, 400),
            "Fugue Flounder": Fish("Fugue Flounder", 0.2, 12, 2, 2.5, 30, 550),
            "Modal Bass": Fish("Modal Bass", 0.3, 12, 6, 3.0, 50, 500)
        }

        self.warehouse = Warehouse()  # Initialize warehouse
        self.vendors = Vendors()  # Initialize vendors

    def total_fertilizer(self):
        """Calculate and return the total fertilizer available in the warehouse."""
        return self.warehouse.total_supplies("Fertilizer")

    def total_feed(self):
        """Calculate and return the total feed available in the warehouse."""
        return self.warehouse.total_supplies("Feed")

    def total_salt(self):
        """Calculate and return the total salt available in the warehouse."""
        return self.warehouse.total_supplies("Salt")

    def add_technician(self, name, specialty):
        """
        Add a technician with the given name and specialty to the hatchery.
        """
        new_technician = Technician(name, specialty)
        self.technicians.append(new_technician)
        print(f"Hired {name}")

    def remove_technicians(self, number):
        """
        Remove a specified number of technicians from the hatchery.
        Technicians are removed starting from the front of the list.
        """
        removed_names = []
        for i in range(number):
            removed_names.append(self.technicians[0].name)
            self.technicians = self.technicians[1:]  # Remove the first technician

        print("Let go of:")
        print(', '.join(removed_names))

    def effective_unspecialised_available_days(self, fish_name):
        """
        Calculate the total available labour days for technicians who do not 
        specialize in the given fish.
        """
        unspecialised_available_days = 0
        for technician in self.technicians:
            if technician.specialty != fish_name:  # Non-specialized technician
                unspecialised_available_days += technician.available_days
        return unspecialised_available_days

    def effective_specialised_available_days(self, fish_name):
        """
        Calculate the total effective labour days for technicians who specialize 
        in the given fish. Specialized technicians work 1.5x more efficiently.
        """
        specialised_available_days = 0
        for technician in self.technicians:
            if technician.specialty == fish_name:  # Specialized technician
                specialised_available_days += technician.available_days
        return specialised_available_days * 3 / 2  # Efficiency multiplier

    def sell_fish(self, fish, quantity_to_sell):
        """
        Sell a specified quantity of fish, deducting resources and labour.
        """
        # Calculate resources and labour required for the sale
        required_days = quantity_to_sell * fish.maintanence_time
        required_fertilizer = quantity_to_sell * fish.fertilizer
        required_feed = quantity_to_sell * fish.feed
        required_salt = quantity_to_sell * fish.salt

        # Update cash balance from the sale
        self.cash_balance += quantity_to_sell * fish.price

        # Deduct labour (specialized technicians first)
        non_deducted_days = required_days
        for technician in self.technicians:
            if non_deducted_days <= 0:
                break
            if technician.specialty == fish.name and technician.available_days > 0:
                non_deducted_days = technician.deduct_days(non_deducted_days, specialty_boolean=True)

        # Deduct remaining labour from non-specialized technicians
        for technician in self.technicians:
            if non_deducted_days <= 0:
                break
            if technician.available_days > 0:
                non_deducted_days = technician.deduct_days(non_deducted_days, specialty_boolean=False)

        # Deduct resources from the warehouse
        self.warehouse.deduct_from_warehouse("Fertilizer", required_fertilizer)
        self.warehouse.deduct_from_warehouse("Feed", required_feed)
        self.warehouse.deduct_from_warehouse("Salt", required_salt)

    def pay_technicians(self):
        """
        Pay the quarterly salaries of all technicians.
        """
        for technician in self.technicians:
            self.cash_balance -= technician.quarterly_salary

    def pay_warehouse_costs(self):
        """
        Deduct the maintenance costs for supplies in both main and auxiliary warehouses.
        """
        for item, cost in self.warehouse.costs.items():
            main_cost = self.warehouse.main[item] * cost
            aux_cost = self.warehouse.auxiliary[item] * cost
            total_cost = main_cost + aux_cost
            self.cash_balance -= round(total_cost, 2)
            print(f"{item} cost:")
            print(f"Main Warehouse: {round(main_cost, 2)} ; Auxiliary Warehouse: {round(aux_cost, 2)}")

    def apply_depreciation(self):
        """
        Apply depreciation to all warehouse supplies, reducing their quantities
        according to predefined rates.
        """
        for item, reduction in self.warehouse.depreciation.items():
            if item == "Fertilizer":  #Fertilizer is rounded to the nearest ml
                self.warehouse.main[item] = math.ceil(self.warehouse.main[item] * 1000 * reduction) / 1000
                self.warehouse.auxiliary[item] = math.ceil(self.warehouse.auxiliary[item] * 1000 * reduction) / 1000
            else:  #Other items are rounded to whole numbers
                self.warehouse.main[item] = math.ceil(self.warehouse.main[item] * reduction)
                self.warehouse.auxiliary[item] = math.ceil(self.warehouse.auxiliary[item] * reduction)

    def restock_warehouse(self, number):
        """
        Restock the warehouse from the selected vendor (1 for Slippery Lakes, 2 for Scaly Wholesaler),
        ensuring supplies are replenished to their capacities if funds are available.
        """
        for item, amount in self.warehouse.main.items():
            cost_per = self.vendors.slippery_lakes[item] if number == 1 else self.vendors.scaly_wholesaler[item]
            main_quantity_needed = self.warehouse.main_capacity[item] - amount
            aux_quantity_needed = self.warehouse.auxiliary_capacity[item] - self.warehouse.auxiliary[item]
            total_cost = round(((main_quantity_needed + aux_quantity_needed) * cost_per), 2)

            if self.cash_balance <= total_cost:
                print(f"Can't restock {item} due to insufficient funds")
                print(f"Need: {total_cost}")
                break
            else:
                self.cash_balance -= total_cost
                self.warehouse.restock_item(item)

    def reset_technicians(self):
        """
        Reset all technicians' available days to their default values.
        """
        for technician in self.technicians:
            technician.reset_available_days()

    def pay_fixed_cost(self):
        """
        Deduct fixed quarterly costs (e.g., rent, utilities) from cash balance.
        """
        self.cash_balance -= 1500

    def display_status(self):
        """
        Display the current financial and operational status of the hatchery,
        including cash, technicians, and warehouse supplies.
        """
        print(f"Cash: {round(self.cash_balance, 2)}")
        print(f"{len(self.technicians)} technician(s):")
        for technician in self.technicians:
            print(technician.name)

        supply_list = ["Fertilizer", "Feed", "Salt"]
        for item in supply_list:
            print(item)
            print(f"In Main Warehouse: {self.warehouse.main[item]}")
            print(f"In Auxiliary Warehouse: {self.warehouse.auxiliary[item]}")
