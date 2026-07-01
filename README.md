# Centre de Tri (Sorting Center System)

## Description
A package sorting center management system that implements data structures (queues and stacks) and sorting algorithms. The system manages incoming packages, prioritizes them, and loads them onto delivery trucks using FIFO and LIFO operations.

## Features
- **Package Management**: Add, track, and manage packages with unique IDs
- **Queue System (FIFO)**: Reception queue for incoming packages
- **Stack System (LIFO)**: Truck stack for package loading
- **Priority-Based Sorting**: Sort packages by priority level (1-5) using Bubble Sort
- **Weight-Based Sorting**: Sort truck packages by weight using Insertion Sort
- **Web Interface**: Flask-based web application for interactive management
- **Command-Line Interface**: Menu-driven CLI for package operations

## Project Files
- **Devoir_Algo.py**: Command-line implementation with interactive menu
- **inter_Devoir_Algo.py**: Flask web application for managing the sorting center
- **templates/**: HTML templates for the web interface

## Technologies
- Python 3
- Flask (for web interface)
- Data Structures: Queue (list FIFO) and Stack (list LIFO)
- Sorting Algorithms: Bubble Sort, Insertion Sort

## How It Works

### Package Structure
Each package (Colis) contains:
- ID: Unique package identifier (4-digit random number)
- Priority: Level 1-5 (higher = more urgent)
- Weight: In kilograms (0.5-30 kg)
- Arrival Order: Sequential numbering based on arrival time
- Destination: Optional delivery destination

### Core Operations
1. **Add Package**: Creates a new package with random properties and adds it to the reception queue
2. **Process Package**: Moves package from reception queue to truck stack (FIFO → LIFO)
3. **Unload Truck**: Removes packages from truck stack
4. **Sort Queue**: Applies Bubble Sort by priority (descending) then arrival order
5. **Sort Stack**: Applies Insertion Sort by weight (ascending)

## Installation

### CLI Version
```bash
python Devoir_Algo.py
```

### Web Version
```bash
# Install Flask (if not already installed)
pip install flask

# Run the web server
python inter_Devoir_Algo.py
```

## Usage

### Command-Line Interface
Run the program and select from the menu:
```
1. Add random package
2. Process package (Queue → Truck)
3. Unload truck
4. Display queue
5. Display truck stack
6. Sort queue by priority
7. Sort truck by weight
8. Quit
```

### Web Interface
Navigate to `http://127.0.0.1:5000` in your browser to:
- View current queue and truck contents
- Add new packages
- Move packages between queue and truck
- Sort packages by priority or weight
- Flash messages indicate all operations

## Algorithms Used

### Bubble Sort (Queue)
- Sorts packages by priority in descending order (5 → 1)
- Secondary sort by arrival order (ascending)
- Used in: `trier_file()`

### Insertion Sort (Truck Stack)
- Sorts packages by weight in ascending order (lightest first)
- Efficient for partially sorted data
- Used in: `trier_pile()`

## Data Structures

### Reception Queue (FIFO)
- First package in → First package out
- Represents incoming package stream
- Sorted by priority when needed

### Truck Stack (LIFO)
- Last package in → First package out
- Represents truck loading order
- Sorted by weight for optimal packing
