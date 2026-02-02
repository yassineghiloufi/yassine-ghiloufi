"""
Transport Management System
Level 4 - Object-Oriented Design
7 Classes: Person, Driver, Vehicle, TransportJob, FileManager, Menu, TransportSystem
All object creation happens here; main.py only calls run_app().
"""

import json
import os
from abc import ABC, abstractmethod


# ============== 1. PERSON (Base Class - Abstraction) ==============
class Person(ABC):
    """Base class representing a person. Demonstrates abstraction."""

    def __init__(self, name: str, person_id: str):
        self._name = name
        self._id = person_id

    def get_name(self) -> str:
        return self._name

    def get_id(self) -> str:
        return self._id

    @abstractmethod
    def get_details(self) -> str:
        """Subclasses must implement this. Enables polymorphism."""
        pass

    def to_dict(self) -> dict:
        return {"name": self._name, "id": self._id}


# ============== 2. DRIVER (Inherits Person - Polymorphism) ==============
class Driver(Person):
    """Driver inherits from Person. get_details() overridden for polymorphism."""

    def __init__(self, name: str, person_id: str, license_number: str):
        super().__init__(name, person_id)
        self._license_number = license_number

    def get_license_number(self) -> str:
        return self._license_number

    def get_details(self) -> str:
        """Polymorphism: Driver-specific details including license."""
        return f"Driver: {self._name} | ID: {self._id} | License: {self._license_number}"

    def to_dict(self) -> dict:
        d = super().to_dict()
        d["license_number"] = self._license_number
        return d

    @classmethod
    def from_dict(cls, data: dict) -> "Driver":
        return cls(
            data["name"],
            data["id"],
            data["license_number"]
        )


# ============== 3. VEHICLE ==============
class Vehicle:
    """Represents a transport vehicle. Encapsulation via private attributes."""

    def __init__(self, plate_number: str, capacity: float):
        self._plate_number = plate_number
        self._capacity = capacity  # e.g. tonnes or cubic metres

    def get_plate_number(self) -> str:
        return self._plate_number

    def get_capacity(self) -> float:
        return self._capacity

    def display_vehicle(self) -> str:
        return f"Vehicle: Plate {self._plate_number} | Capacity: {self._capacity}"

    def to_dict(self) -> dict:
        return {"plate_number": self._plate_number, "capacity": self._capacity}

    @classmethod
    def from_dict(cls, data: dict) -> "Vehicle":
        return cls(data["plate_number"], data["capacity"])


# ============== 4. TRANSPORT JOB ==============
class TransportJob:
    """A transport job with cost calculation. Polymorphism-ready (calculate_cost)."""

    _BASE_RATE = 50.0
    _RATE_PER_KM = 2.0
    _RATE_PER_KG = 0.10

    def __init__(self, job_id: str, distance: float, weight: float, vehicle: Vehicle, driver: Driver):
        self._job_id = job_id
        self._distance = distance
        self._weight = weight
        self._vehicle = vehicle
        self._driver = driver

    def get_job_id(self) -> str:
        return self._job_id

    def get_distance(self) -> float:
        return self._distance

    def get_weight(self) -> float:
        return self._weight

    def get_vehicle(self) -> Vehicle:
        return self._vehicle

    def get_driver(self) -> Driver:
        return self._driver

    def calculate_cost(self) -> float:
        """Polymorphism-ready: cost = base + distance*rate + weight*rate."""
        return (
            self._BASE_RATE
            + (self._distance * self._RATE_PER_KM)
            + (self._weight * self._RATE_PER_KG)
        )

    def get_summary(self) -> str:
        cost = self.calculate_cost()
        return (
            f"Job {self._job_id} | Distance: {self._distance} km | Weight: {self._weight} kg | "
            f"Cost: ${cost:.2f} | {self._driver.get_details()} | {self._vehicle.display_vehicle()}"
        )

    def to_dict(self, vehicle_index: int, driver_index: int) -> dict:
        return {
            "job_id": self._job_id,
            "distance": self._distance,
            "weight": self._weight,
            "vehicle_index": vehicle_index,
            "driver_index": driver_index,
        }


# ============== 5. FILE MANAGER (Encapsulation) ==============
class FileManager:
    """Handles saving and loading data to/from JSON. Demonstrates encapsulation."""

    def __init__(self, filename: str = "data.json"):
        self._filename = filename

    def get_filename(self) -> str:
        return self._filename

    def save_data(self, vehicles: list, drivers: list, jobs: list, vehicle_indices: list, driver_indices: list) -> bool:
        """Save vehicles, drivers, and jobs (with indices for jobs) to JSON."""
        try:
            data = {
                "vehicles": [v.to_dict() for v in vehicles],
                "drivers": [d.to_dict() for d in drivers],
                "jobs": [
                    jobs[i].to_dict(vehicle_indices[i], driver_indices[i])
                    for i in range(len(jobs))
                ],
            }
            with open(self._filename, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except Exception:
            return False

    def load_data(self) -> tuple:
        """
        Load data from JSON. Returns (vehicles, drivers, jobs) or empty lists.
        Jobs are reconstructed with vehicle and driver references.
        """
        vehicles = []
        drivers = []
        jobs = []
        if not os.path.exists(self._filename):
            return vehicles, drivers, jobs
        try:
            with open(self._filename, "r", encoding="utf-8") as f:
                data = json.load(f)
            vehicles = [Vehicle.from_dict(v) for v in data.get("vehicles", [])]
            drivers = [Driver.from_dict(d) for d in data.get("drivers", [])]
            for j in data.get("jobs", []):
                vi = j.get("vehicle_index", 0)
                di = j.get("driver_index", 0)
                if vi < len(vehicles) and di < len(drivers):
                    job = TransportJob(
                        j["job_id"], j["distance"], j["weight"],
                        vehicles[vi], drivers[di]
                    )
                    jobs.append(job)
            return vehicles, drivers, jobs
        except Exception:
            return [], [], []


# ============== 6. MENU (Dynamic menus, loops & conditionals) ==============
class Menu:
    """Controls all dynamic menus and user navigation."""

    @staticmethod
    def show_main_menu() -> str:
        print("\n" + "=" * 40)
        print("   TRANSPORT MANAGEMENT SYSTEM")
        print("=" * 40)
        print("1. Manage Vehicles")
        print("2. Manage Drivers")
        print("3. Transport Jobs")
        print("4. Exit")
        print("=" * 40)
        return input("Select option (1-4): ").strip()

    @staticmethod
    def show_vehicles_submenu() -> str:
        print("\n--- Manage Vehicles ---")
        print("1. Add Vehicle")
        print("2. View Vehicles")
        print("3. Back")
        return input("Select option (1-3): ").strip()

    @staticmethod
    def show_drivers_submenu() -> str:
        print("\n--- Manage Drivers ---")
        print("1. Add Driver")
        print("2. View Drivers")
        print("3. Back")
        return input("Select option (1-3): ").strip()

    @staticmethod
    def show_jobs_submenu() -> str:
        print("\n--- Transport Jobs ---")
        print("1. Create Job")
        print("2. View Jobs")
        print("3. Back")
        return input("Select option (1-3): ").strip()

    @staticmethod
    def run_vehicles_menu(system: "TransportSystem") -> None:
        """Loop for vehicles submenu."""
        while True:
            choice = Menu.show_vehicles_submenu()
            if choice == "1":
                system.add_vehicle_interactive()
            elif choice == "2":
                system.view_vehicles()
            elif choice == "3":
                break
            else:
                print("Invalid option. Try again.")

    @staticmethod
    def run_drivers_menu(system: "TransportSystem") -> None:
        """Loop for drivers submenu."""
        while True:
            choice = Menu.show_drivers_submenu()
            if choice == "1":
                system.add_driver_interactive()
            elif choice == "2":
                system.view_drivers()
            elif choice == "3":
                break
            else:
                print("Invalid option. Try again.")

    @staticmethod
    def run_jobs_menu(system: "TransportSystem") -> None:
        """Loop for transport jobs submenu."""
        while True:
            choice = Menu.show_jobs_submenu()
            if choice == "1":
                system.create_job_interactive()
            elif choice == "2":
                system.view_jobs()
            elif choice == "3":
                break
            else:
                print("Invalid option. Try again.")


# ============== 7. TRANSPORT SYSTEM (Main Controller) ==============
class TransportSystem:
    """Main controller that connects all components."""

    def __init__(self):
        self._vehicles = []
        self._drivers = []
        self._jobs = []
        self._job_vehicle_indices = []
        self._job_driver_indices = []
        self._file_manager = FileManager("data.json")
        self._load_data()

    def _load_data(self) -> None:
        """Load data from JSON on startup."""
        self._vehicles, self._drivers, job_list = self._file_manager.load_data()
        self._jobs = list(job_list)
        self._job_vehicle_indices = []
        self._job_driver_indices = []
        for job in self._jobs:
            try:
                vi = self._vehicles.index(job.get_vehicle())
                di = self._drivers.index(job.get_driver())
            except ValueError:
                vi, di = 0, 0
            self._job_vehicle_indices.append(vi)
            self._job_driver_indices.append(di)

    def _save_data(self) -> None:
        self._file_manager.save_data(
            self._vehicles, self._drivers, self._jobs,
            self._job_vehicle_indices, self._job_driver_indices
        )
        print("Data saved to data.json")

    def add_vehicle_interactive(self) -> None:
        plate = input("Enter plate number: ").strip()
        if not plate:
            print("Plate number cannot be empty.")
            return
        try:
            capacity = float(input("Enter capacity (e.g. tonnes): ").strip())
        except ValueError:
            print("Invalid capacity. Enter a number.")
            return
        self._vehicles.append(Vehicle(plate, capacity))
        self._save_data()
        print("Vehicle added successfully.")

    def view_vehicles(self) -> None:
        if not self._vehicles:
            print("No vehicles registered.")
            return
        print("\n--- Registered Vehicles ---")
        for i, v in enumerate(self._vehicles, 1):
            print(f"  {i}. {v.display_vehicle()}")

    def add_driver_interactive(self) -> None:
        name = input("Enter driver name: ").strip()
        person_id = input("Enter driver ID: ").strip()
        license_number = input("Enter license number: ").strip()
        if not name or not person_id or not license_number:
            print("All fields are required.")
            return
        self._drivers.append(Driver(name, person_id, license_number))
        self._save_data()
        print("Driver added successfully.")

    def view_drivers(self) -> None:
        if not self._drivers:
            print("No drivers registered.")
            return
        print("\n--- Registered Drivers ---")
        for i, d in enumerate(self._drivers, 1):
            print(f"  {i}. {d.get_details()}")

    def create_job_interactive(self) -> None:
        if not self._vehicles:
            print("Add at least one vehicle first.")
            return
        if not self._drivers:
            print("Add at least one driver first.")
            return
        job_id = input("Enter job ID: ").strip()
        if not job_id:
            print("Job ID cannot be empty.")
            return
        try:
            distance = float(input("Enter distance (km): ").strip())
            weight = float(input("Enter weight (kg): ").strip())
        except ValueError:
            print("Distance and weight must be numbers.")
            return
        self.view_vehicles()
        try:
            v_choice = int(input("Select vehicle number: ").strip())
            vehicle = self._vehicles[v_choice - 1]
        except (ValueError, IndexError):
            print("Invalid vehicle selection.")
            return
        self.view_drivers()
        try:
            d_choice = int(input("Select driver number: ").strip())
            driver = self._drivers[d_choice - 1]
        except (ValueError, IndexError):
            print("Invalid driver selection.")
            return
        job = TransportJob(job_id, distance, weight, vehicle, driver)
        self._jobs.append(job)
        self._job_vehicle_indices.append(self._vehicles.index(vehicle))
        self._job_driver_indices.append(self._drivers.index(driver))
        self._save_data()
        print(f"Job created. Cost: ${job.calculate_cost():.2f}")

    def view_jobs(self) -> None:
        if not self._jobs:
            print("No transport jobs yet.")
            return
        print("\n--- Transport Jobs & Summaries ---")
        total_cost = 0.0
        for j in self._jobs:
            print(j.get_summary())
            total_cost += j.calculate_cost()
        print(f"\nTotal cost (all jobs): ${total_cost:.2f}")

    def run(self) -> None:
        """Main loop: show main menu and dispatch to submenus."""
        print("Welcome to the Transport Management System.")
        print("Data is loaded from data.json (if present).")
        while True:
            choice = Menu.show_main_menu()
            if choice == "1":
                Menu.run_vehicles_menu(self)
            elif choice == "2":
                Menu.run_drivers_menu(self)
            elif choice == "3":
                Menu.run_jobs_menu(self)
            elif choice == "4":
                self._save_data()
                print("Goodbye.")
                break
            else:
                print("Invalid option. Please enter 1, 2, 3, or 4.")


def run_app() -> None:
    """Entry point: creates the application and runs it. No objects created in main.py."""
    system = TransportSystem()
    system.run()
