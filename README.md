# Laptop Recommendation System
## Tahani Fuzzy Database Model Implementation

### Overview
This is a complete Laptop Recommendation System built using the **Tahani Fuzzy Database Model** with Python and Tkinter GUI. The system allows users to find laptops based on fuzzy criteria (like "cheap," "medium RAM," "high performance") and provides an admin interface for database and fuzzy function management.

---

## Features

### 1. User Interface
- **Fuzzy Criteria Selection**: Choose preferences for:
  - Price (Cheap, Medium, Expensive)
  - RAM (Small, Medium, Large)
  - Storage (Small, Medium, Large)
  - Screen Resolution (Low, Medium, High)
  - Performance/Benchmark Score (Low, Medium, High)

- **Additional Filters**:
  - Extra RAM slot required? (Yes/No/Any)
  - Extra Storage slot required? (Yes/No/Any)
  - Processor preference (Intel/AMD/Any)

- **Logical Operators**:
  - **AND**: Laptops must satisfy ALL criteria (intersection/minimum)
  - **OR**: Laptops can satisfy ANY criteria (union/maximum)

- **Ranked Recommendations**: Results are sorted by membership degree (match score)

### 2. Admin Interface

#### Database Management (CRUD)
- **Create**: Add new laptop entries
- **Read**: View all laptops with detailed information
- **Update**: Edit existing laptop entries
- **Delete**: Remove laptop entries

#### Fuzzy Function Configuration
- **Change Membership Function Type**:
  - Triangular
  - Trapezoidal
  - Gaussian

- **Modify Bounds**: Adjust parameters for each fuzzy set
- **Real-time Updates**: Changes immediately affect query results
- **Reset to Defaults**: Restore original fuzzy configurations

---

## Project Structure

```
Fuzzy Database/
│
├── main.py                  # Main application entry point
├── database.py              # Database operations (CRUD)
├── fuzzy_functions.py       # Fuzzy membership function implementations
├── tahani_query.py          # Tahani fuzzy query engine
├── admin_gui.py             # Admin interface (Tkinter)
├── user_gui.py              # User interface (Tkinter)
├── requirements.txt         # Python dependencies (none required!)
├── README.md                # This file
│
├── laptops.json             # Laptop database (auto-generated)
└── fuzzy_config.json        # Fuzzy function config (auto-generated)
```

---

## Installation & Setup

### Prerequisites
- **Python 3.7 or higher**
- **Tkinter** (usually comes pre-installed with Python)

### Verify Tkinter Installation
```bash
python -m tkinter
```
A small window should appear. If not, install tkinter:

**Windows/Mac**: Tkinter comes with Python by default

**Linux (Ubuntu/Debian)**:
```bash
sudo apt-get install python3-tk
```

**Linux (Fedora)**:
```bash
sudo dnf install python3-tkinter
```

### No Additional Packages Required!
This system uses only Python's standard library. No pip installations needed.

---

## Running the Application

### Quick Start
```bash
cd "d:\HERDIN\CODE\Python\Fuzzy Logic\Fuzzy Database"
python main.py
```

### First Launch
On first launch, the system will automatically:
1. Create `laptops.json` with sample data (8 laptops)
2. Create `fuzzy_config.json` with default membership functions

---

## Usage Guide

### User Mode (Find Laptops)

1. **Launch the application**: Run `main.py`
2. **Click "Find Laptops (User Mode)"**
3. **Select your preferences**:
   - Choose fuzzy categories (e.g., "Cheap" price, "Large" RAM)
   - Add optional filters (RAM slot, processor type, etc.)
4. **Choose matching logic**:
   - **AND**: Strict matching (all criteria must be satisfied)
   - **OR**: Flexible matching (any criteria can be satisfied)
5. **Click "Find Recommendations"**
6. **View results** ranked by match score

### Admin Mode

#### Database Management
1. **Click "Admin Panel"**
2. **Database Management Tab**:
   - View all laptops in the table
   - Click on a laptop to see details
   - **Add New**: Create a new laptop entry
   - **Edit**: Modify selected laptop
   - **Delete**: Remove selected laptop
   - **Refresh**: Reload the database

#### Fuzzy Function Configuration
1. **Fuzzy Function Configuration Tab**:
   - Select an **Attribute** (e.g., price, ram)
   - Select a **Fuzzy Set** (e.g., cheap, medium, expensive)
   - View current function type and parameters
   - **Modify**:
     - Change function type (triangular/trapezoidal/gaussian)
     - Adjust parameters
     - Click "Update Function"
   - **Reset to Defaults**: Restore original settings

---

## Technical Details

### Tahani Fuzzy Query Model

The system implements the Tahani model for fuzzy database queries:

1. **Membership Calculation**: For each laptop, calculate membership degree for each selected fuzzy criterion
   
2. **Aggregation**:
   - **AND operator**: `min(memberships)` - Takes the minimum membership degree
   - **OR operator**: `max(memberships)` - Takes the maximum membership degree

3. **Ranking**: Sort results by overall membership degree (descending)

### Fuzzy Membership Functions

#### Triangular Function
```python
μ(x) = {
    0,              if x ≤ a or x ≥ c
    (x-a)/(b-a),    if a < x ≤ b
    (c-x)/(c-b),    if b < x < c
}
```
Parameters: [a, b, c] where b is the peak

#### Trapezoidal Function
```python
μ(x) = {
    0,              if x ≤ a or x ≥ d
    (x-a)/(b-a),    if a < x ≤ b
    1,              if b < x < c
    (d-x)/(d-c),    if c ≤ x < d
}
```
Parameters: [a, b, c, d] where [b, c] is the plateau

#### Gaussian Function
```python
μ(x) = exp(-(x-mean)²/(2*σ²))
```
Parameters: [mean, σ] where σ is standard deviation

### Database Schema

Each laptop has the following attributes:

| Field | Type | Description |
|-------|------|-------------|
| `id` | int | Unique identifier (auto-generated) |
| `brand` | string | Laptop brand (e.g., "Dell", "HP") |
| `processor` | string | CPU model (e.g., "Intel i5-1135G7") |
| `price` | float | Price in IDR (Indonesian Rupiah) |
| `ram` | int | RAM size in GB |
| `storage` | int | Storage capacity in GB |
| `screen_resolution` | int | Horizontal resolution (e.g., 1920, 2560) |
| `benchmark_score` | int | Performance benchmark score |
| `ram_slot` | bool | Extra RAM slot available? |
| `storage_slot` | bool | Extra storage slot available? |

---

## Default Fuzzy Sets

### Price (IDR)
- **Cheap**: Trapezoidal [0, 0, 9,500,000, 12,500,000]
- **Medium**: Triangular [9,500,000, 15,500,000, 22,000,000]
- **Expensive**: Trapezoidal [19,000,000, 25,000,000, 47,000,000, 47,000,000]

### RAM (GB)
- **Small**: Trapezoidal [0, 0, 6, 10]
- **Medium**: Triangular [8, 12, 18]
- **Large**: Trapezoidal [16, 24, 64, 64]

### Storage (GB)
- **Small**: Trapezoidal [0, 0, 200, 300]
- **Medium**: Triangular [256, 512, 768]
- **Large**: Trapezoidal [512, 1024, 4096, 4096]

### Screen Resolution
- **Low**: Trapezoidal [0, 0, 1366, 1600]
- **Medium**: Triangular [1600, 1920, 2560]
- **High**: Trapezoidal [2560, 3840, 7680, 7680]

### Benchmark Score
- **Low**: Trapezoidal [0, 0, 6000, 8000]
- **Medium**: Triangular [7000, 9000, 11000]
- **High**: Trapezoidal [10000, 12000, 20000, 20000]

---

## Example Usage Scenarios

### Scenario 1: Budget Gaming Laptop
**User Selections**:
- Price: Cheap
- RAM: Large
- Performance: High
- Operator: AND

**Result**: Laptops that are affordable AND have high RAM AND high performance

### Scenario 2: General Purpose Laptop
**User Selections**:
- Price: Medium
- RAM: Medium
- Storage: Medium
- Operator: AND

**Result**: Well-balanced mid-range laptops

### Scenario 3: Flexible Search
**User Selections**:
- Price: Cheap
- Performance: High
- Operator: OR

**Result**: Laptops that are either cheap OR high performance (more results, varied relevance)

---

## Code Architecture

### Modular Design
- **Separation of Concerns**: Database, fuzzy logic, query engine, and UI are separate modules
- **MVC Pattern**: Model (database), View (GUI), Controller (query engine)
- **Reusability**: Each module can be used independently

### Key Classes

1. **LaptopDatabase**: Handles CRUD operations and JSON persistence
2. **FuzzyMembershipFunctions**: Manages membership function configurations
3. **TahaniFuzzyQuery**: Implements Tahani query algorithm
4. **AdminGUI**: Admin interface with database and config management
5. **UserGUI**: User interface for laptop search
6. **LaptopRecommendationApp**: Main application coordinator

---

## Customization

### Adding New Laptops
Use the Admin Panel → Database Management → Add New

### Modifying Fuzzy Sets
Use the Admin Panel → Fuzzy Function Configuration
- Change function types
- Adjust boundaries
- Add new fuzzy sets by editing `fuzzy_config.json`

### Adding New Attributes
1. Update `database.py` to include new attributes in laptop schema
2. Update `fuzzy_config.json` to add fuzzy sets for new attributes
3. Update `user_gui.py` to add UI controls for new criteria

---

## Troubleshooting

### "No module named tkinter"
Install tkinter for your OS (see Installation section)

### Database/Config Files Missing
Delete `laptops.json` and `fuzzy_config.json` and restart the app to regenerate defaults

### No Results Found
- Try using OR operator instead of AND
- Adjust fuzzy set boundaries in Admin Panel
- Check if database has laptops matching your criteria

---

## Sample Data

The system comes with 8 pre-loaded laptops:
1. Dell - Intel i5, Rp 10,200,000, 8GB RAM
2. HP - AMD Ryzen 5, Rp 11,000,000, 16GB RAM
3. Lenovo - Intel i7, Rp 18,800,000, 16GB RAM
4. ASUS - AMD Ryzen 7, Rp 23,500,000, 32GB RAM
5. Acer - Intel i3, Rp 7,000,000, 4GB RAM
6. MSI - Intel i9, Rp 34,500,000, 32GB RAM
7. Apple - M1, Rp 28,200,000, 16GB RAM
8. Samsung - Intel i5, Rp 14,100,000, 8GB RAM

---

## Future Enhancements

Possible extensions:
- Export/import database as CSV/Excel
- Graphical visualization of membership functions
- More fuzzy operators (weighted average, etc.)
- User preference learning
- Multi-language support
- Web-based interface

---

## License

This project is open-source and free to use for educational purposes.

---

## Credits

Developed using:
- **Python 3.x**
- **Tkinter** (Standard GUI Library)
- **Tahani Fuzzy Database Model**

---

## Contact

For questions or improvements, please refer to the code comments or extend the system based on your needs.

---

**Enjoy finding your perfect laptop! 💻✨**
