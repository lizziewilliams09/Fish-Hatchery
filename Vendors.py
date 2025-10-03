class Vendors:
    """
    Represents the vendors that supply fertilizer, feed, and salt to the hatchery.

    Vendors:
    - Slippery Lakes: Offers lower prices for feed and salt but higher prices for fertilizer.
    - Scaly Wholesaler: Offers lower prices for fertilizer but higher prices for feed and salt.
    """

    def __init__(self):
        """
        Initializes the Vendors class with predefined prices for supplies from two vendors:
        - Slippery Lakes
        - Scaly Wholesaler

        Attributes:
        ----------
        slippery_lakes : dict
            A dictionary containing the prices of "Fertilizer", "Feed", and "Salt" from Slippery Lakes.
        scaly_wholesaler : dict
            A dictionary containing the prices of "Fertilizer", "Feed", and "Salt" from Scaly Wholesaler.
        """
        # Prices for supplies from Slippery Lakes
        self.slippery_lakes = {
            "Fertilizer": 0.3,  # Price per unit of fertilizer
            "Feed": 0.1,        # Price per unit of feed
            "Salt": 0.05        # Price per unit of salt
        }

        # Prices for supplies from Scaly Wholesaler
        self.scaly_wholesaler = {
            "Fertilizer": 0.2,  # Price per unit of fertilizer
            "Feed": 0.4,        # Price per unit of feed
            "Salt": 0.25        # Price per unit of salt
        }
