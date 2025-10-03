class Warehouse:
    """
    Represents the warehouse system for storing supplies required by the hatchery.

    The warehouse has:
    - Main and auxiliary storage for three types of supplies: fertilizer, feed, and salt.
    - Capacities for both main and auxiliary storage for each item.
    - Depreciation rates that reduce stored quantities each quarter.
    - Maintenance costs associated with the supplies in both main and auxiliary storage.
    """

    def __init__(self):
        """
        Initializes the warehouse with default capacities, storage levels, depreciation rates,
        and costs for fertilizer, feed, and salt.
        """
        self.main_capacity = {"Fertilizer": 20, "Feed": 400, "Salt": 200}  # Max capacities for main warehouse
        self.main = self.main_capacity.copy()  #current levels in the main warehouse

        self.auxiliary_capacity = {"Fertilizer": 10, "Feed": 200, "Salt": 100}  # Max capacities for auxiliary warehouse
        self.auxiliary = self.auxiliary_capacity.copy()  #Current levels in the auxiliary warehouse

        self.depreciation = {"Fertilizer": 0.6, "Feed": 0.9, "Salt": 1}  # Depreciation rates for supplies
        self.costs = {"Fertilizer": 0.1, "Feed": 1, "Salt": 1}  #maintenance costs per unit of each supply

    def total_supplies(self, item):
        """
        Calculates the total quantity of a specific item available in the warehouse.

        Parameters:
        ----------
        item : str
            The name of the item (e.g., "Fertilizer", "Feed", "Salt").

        Returns:
        -------
        float
            The total quantity of the specified item across main and auxiliary storage.
        """
        return self.main[item] + self.auxiliary[item]

    def deduct_from_warehouse(self, item, amount):
        """
        Deducts a specified amount of an item from the warehouse.

        If the main warehouse does not have enough of the item, the remaining amount
        is deducted from the auxiliary warehouse.

        Parameters:
        ----------
        item : str
            The name of the item to deduct (e.g., "Fertilizer", "Feed", "Salt").
        amount : float
            The quantity of the item to deduct.
        """
        if self.main[item] >= amount:
            # Deduct entirely from the main warehouse
            self.main[item] -= amount
        else:
            # Deduct what is available in the main warehouse
            amount -= self.main[item]
            self.main[item] = 0
            # Deduct the remaining amount from the auxiliary warehouse
            self.auxiliary[item] -= amount

    def restock_item(self, item):
        """
        Restocks a specific item in the warehouse to its full capacity in both
        the main and auxiliary storage.

        Parameters:
        ----------
        item : str
            The name of the item to restock (e.g., "Fertilizer", "Feed", "Salt").
        """
        #Reset levels to their respective maximum capacities
        self.main[item] = self.main_capacity[item]
        self.auxiliary[item] = self.auxiliary_capacity[item]
        print(f"RESTOCKED {item}")
