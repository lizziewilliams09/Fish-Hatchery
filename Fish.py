class Fish:
    """
    Represents a type of fish in the hatchery.

    Each fish has:
    - A name.
    - Resource requirements: fertilizer, feed, and salt per fish.
    - Maintenance time required to take care of the fish (in days).
    - Market demand (maximum quantity that can be sold).
    - Selling price per unit.
    """

    def __init__(self, name, fertilizer, feed, salt, maintanence_time, demand, price):
        """
        Initializes a Fish object with its attributes.

        Parameters:
        ----------
        name : str
            The name of the fish type.
        fertilizer : float
            The amount of fertilizer required per fish (in litres).
        feed : float
            The amount of feed required per fish (in kilograms).
        salt : float
            The amount of salt required per fish (in kilograms).
        maintanence_time : float
            The maintenance time required per fish (in days).
        demand : int
            The market demand for the fish (maximum units that can be sold).
        price : float
            The selling price of one unit of the fish (in currency units).
        """
        self.name = name  # Name of the fish type
        self.fertilizer = fertilizer  # Fertilizer needed per fish
        self.feed = feed  # Feed required per fish
        self.salt = salt  # Salt required per fish
        self.maintanence_time = maintanence_time  # Maintenance time per fish in days
        self.demand = demand  # Maximum market demand for the fish
        self.price = price  # Selling price per fish
