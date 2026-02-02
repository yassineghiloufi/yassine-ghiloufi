# Transport Management System

A console-based Transport Management System built with object-oriented design (Level 4). It automates transport job creation, cost calculation, and record management.

## Features

- **Manage vehicles** – Add and view vehicles (plate number, capacity)
- **Manage drivers** – Add and view drivers (name, ID, license number)
- **Transport jobs** – Create jobs (distance, weight), assign vehicle and driver
- **Automatic cost calculation** – Base rate + distance + weight
- **View jobs and summaries** – List all jobs with total cost
- **Data persistence** – Save and load from `data.json`
- **Dynamic menu system** – Main menu with submenus (loops and conditionals)

## How to Run

**Run only from `main.py`:**

```bash
python main.py
```

Requires **Python 3.7+** (standard library only).

## Project Structure

| File | Purpose |
|------|---------|
| **main.py** | Entry point only. Contains minimal logic (no object creation); imports and calls `run_app()`. |
| **transport_system.py** | All 7 classes (Person, Driver, Vehicle, TransportJob, FileManager, Menu, TransportSystem) and the `run_app()` function that creates the application and runs it. |
| **data.json** | Created automatically when you save data; loaded on startup. |

Design rules: the program runs only from `main.py`, and `main.py` does not create any objects—all instantiation happens inside `run_app()` in `transport_system.py`.

## Class Design (7 Classes)

| Class | Role |
|-------|------|
| **Person** | Base class (abstraction); `name`, `id`, `get_details()` |
| **Driver** | Inherits Person; adds `license_number`; polymorphic `get_details()` |
| **Vehicle** | `plate_number`, `capacity`; `display_vehicle()` |
| **TransportJob** | `job_id`, `distance`, `weight`, vehicle, driver; `calculate_cost()` |
| **FileManager** | Save/load JSON (encapsulation) |
| **Menu** | Dynamic menus and user navigation |
| **TransportSystem** | Main controller; connects all components |

## OOP Pillars

- **Encapsulation** – Private attributes (`_name`, `_id`, etc.) with getters and methods.
- **Inheritance** – `Driver` extends `Person`.
- **Polymorphism** – `get_details()` returns different strings for Person vs Driver; `calculate_cost()` is overridable.
- **Abstraction** – `Person` is an abstract base class with `get_details()` as abstract method.

## Menu Structure

```
1. Manage Vehicles
   1. Add Vehicle    2. View Vehicles    3. Back
2. Manage Drivers
   1. Add Driver     2. View Drivers    3. Back
3. Transport Jobs
   1. Create Job     2. View Jobs        3. Back
4. Exit
```

## Data File

Data is stored in **`data.json`** in the same folder. It is created on first save and loaded automatically when the program starts.
