# Hatchery Management Simulation

This project is a text-based simulation of a fish hatchery. It simulates the quarterly operations of a hatchery, including managing technicians, selling fish, restocking supplies, and tracking finances. The main goal is to keep the hatchery running profitably while balancing constraints like labour, supplies, and market demand. The simulation runs for a set number of quarters or until the hatchery goes bankrupt.

## Key Features
1. Technician Management: Technicians maintain and sell fish. Specialized technicians can maintain their specialty fish type more efficiently (in 2/3 the normal time).
2. Fish Inventory: Six fish species with distinct resource and labour requirements, market demands, and prices are managed.
3. Warehouses: Main and auxiliary warehouses store supplies (fertilizer, feed, salt) with fixed capacities, depreciation rates, and maintenance costs.
4. Vendors: Two vendors offer different pricing strategies for supplies.
5. Financial Management: Tracks cash flow, technician salaries, warehouse costs, and sales revenue.

---

## File Descriptions

### 1. `main.py`
- It handles user input and executes the quarterly operations using the Hatchery class, including:
  - Adding/removing technicians.
  - Selling fish and validating constraints (labour, demand, and supply). I chose to keep the constraints in the main.py and not the hatchery so I could use a while loop when prompting in case of errors.
  - Paying technicians and warehouse costs.
  - Applying depreciation and restocking supplies.
  - Displaying hatchery status and checking for bankruptcy.

### 2. `Hatchery.py`
- Contains the Hatchery class, which has functions for all the main operations (it refers to the other classes as well).
- Manages cash flow and technician operations.
- Tracks fish inventory and sales.
- Handles warehouse restocking and depreciation.
- Calculates effective labour availability for specialized and unspecialized technicians. This is used in the main.py to determine whether a sale can be made or not.

### 3. `Technician.py`
- Defines the Technician class, representing hatchery employees:
  - Each technician has a name, specialization (optional), and 45 available labour days per quarter.
  - Deducts days worked when selling fish. When I added specialized technicians, I decided to update their hours one by one during fish sales. This made more sense to me since it let me prioritize specialized labour and adjust hours as needed.
  - Resets the available days for the end of the quarter.

### 4. `Fish.py`
- Defines the Fish class, representing the hatchery's fish inventory:
  - Stores attributes for each fish species, such as fertilizer, feed, salt requirements, maintenance time, market demand, and price.

### 5. `Warehouse.py`
- Defines the Warehouse class, which manages supply storage and costs:
  - Tracks capacities and current levels for main and auxiliary warehouses. I chose to keep this in the warehouse class, because in the Hatchery class all that is needed is total levels of the supplies.
  - Applies depreciation and deducts supplies based on fish sales. When depreciation for supplies is rounded up, I chose to round the fertilizer up to the nearest ml.
  - Restocks individual items to their full capacity. Restocking is performed item-by-item rather than by warehouse type. I think this reflects the normal way things are restocked more.
  - Calculates total supplies available across both warehouses.

### 6. `Vendors.py`
- Defines the Vendors class, representing two suppliers and their price information.
