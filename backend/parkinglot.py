import heapq
import math
import time
from typing import Dict, List
from enums import VehicleType
from models import ParkingSlot, Vehicle

class ParkingLot:

    def __init__(self):

        self.available_slots: Dict[VehicleType, List[ParkingSlot]] = {
            VehicleType.COMPACT: [],
            VehicleType.REGULAR: [],
            VehicleType.LARGE: []
        }

        self.active_assignments = {}
        self.vehicle_data = {}
        self.all_slots = {}

        self.hourly_rate = {
            VehicleType.COMPACT: 100,
            VehicleType.REGULAR: 150,
            VehicleType.LARGE: 300
        }

    def add_slot(self, slot_id: int, slot_type: VehicleType, distance: int):

        if slot_id in self.all_slots:
            print(f"Error: Slot ID {slot_id} already exists.")
            return

        new_slot = ParkingSlot(distance=distance, slot_id=slot_id, slot_type=slot_type)

        self.all_slots[slot_id] = new_slot
        heapq.heappush(self.available_slots[slot_type], new_slot)

        print(f"Slot {slot_id} ({slot_type.name}) added at distance {distance}.")


    def park_vehicle(self, vehicle_number: str, vehicle_type: VehicleType, est_duration: int):

        if vehicle_number in self.active_assignments:
            print(f"Vehicle {vehicle_number} is already parked.")
            return

        eligible_types = [t for t in VehicleType if t.value >= vehicle_type.value]

        best_slot = None
        chosen_type = None

        for t in eligible_types:
            if self.available_slots[t]:
                nearest = self.available_slots[t][0]

                if best_slot is None or nearest.distance < best_slot.distance:
                    best_slot = nearest
                    chosen_type = t

        if best_slot:

            heapq.heappop(self.available_slots[chosen_type])
            best_slot.is_occupied = True

            vehicle = Vehicle(vehicle_number, vehicle_type, est_duration)

            self.active_assignments[vehicle_number] = best_slot
            self.vehicle_data[vehicle_number] = vehicle

            print(f"Vehicle {vehicle_number} parked in Slot {best_slot.slot_id}")

        else:
            print("No suitable slots available.")


    def remove_vehicle(self, vehicle_number: str):

        if vehicle_number not in self.active_assignments:
            print("Vehicle not found.")
            return

        slot = self.active_assignments.pop(vehicle_number)
        vehicle = self.vehicle_data.pop(vehicle_number)

        elapsed_mins = (time.time() - vehicle.entry_time) / 60
        hours = max(1, elapsed_mins)

        fee = hours * self.hourly_rate[vehicle.vehicle_type]

        slot.is_occupied = False
        heapq.heappush(self.available_slots[slot.slot_type], slot)

        print(f"Vehicle {vehicle_number} removed from Slot {slot.slot_id}")
        print(f"Parking Fee: ₹{fee:.2f}")


    def display_grid(self):

        if not self.all_slots:
            print("Parking lot empty")
            return

        sorted_ids = sorted(self.all_slots.keys())

        cols = 4 if len(sorted_ids) > 4 else len(sorted_ids)
        rows = math.ceil(len(sorted_ids) / cols)

        print("\nParking Layout\n")

        for r in range(rows):

            row_str = ""

            for c in range(cols):

                idx = r * cols + c

                if idx < len(sorted_ids):

                    s_id = sorted_ids[idx]
                    slot = self.all_slots[s_id]

                    type_char = slot.slot_type.name[0]
                    occ = "*" if slot.is_occupied else " "

                    row_str += f"| {s_id:02}({type_char}){occ} "

                else:
                    row_str += "|       "

            print(row_str + "|")

        print()


    def display_status(self):

        total = len(self.all_slots)
        occupied = len(self.active_assignments)

        print(f"\nStatus: {occupied}/{total} slots occupied")

        self.display_grid()

# This file implements the main ParkingLot class which handles
# all operations of the parking system.
#
# Key Data Structures Used:
#
# 1. Min-Heap (heapq)
# Used to store available parking slots so the nearest
# available slot can be retrieved in O(log n) time.
# The parking system uses a Min-Heap (implemented using Python's
# heapq library) to efficiently allocate the nearest available
# parking slot to a vehicle.
#
# Each ParkingSlot object stores a 'distance' attribute, which
# represents how far the slot is from the entrance.
#
# Because ParkingSlot has 'order=True', heapq automatically
# orders slots based on the distance value.
#
# When a vehicle arrives:
# 1. The system checks the heap of available slots.
# 2. The slot with the smallest distance (nearest) is always
#    at index 0 of the heap.
# 3. heapq.heappop() removes and returns this slot.
#
# Time Complexity:
# Insert Slot → O(log n)
# Remove Nearest Slot → O(log n)
# Access Nearest Slot → O(1)
#
# This ensures fast allocation even when the parking lot has
# a large number of slots.
# ------------------------------------------------------------
#
# 2. Hash Maps (Python Dictionaries)
#
# Python dictionaries are used as Hash Maps to achieve constant
# time lookup operations.
#
# These maps store important system information:
#
# active_assignments
#   Maps Vehicle Number → ParkingSlot
#   Used to quickly find where a vehicle is parked.
#
# vehicle_data
#   Maps Vehicle Number → Vehicle Object
#   Used to store vehicle information and entry time.
#
# all_slots
#   Maps Slot ID → ParkingSlot Object
#   Used to quickly access slot details when displaying
#   the parking grid.
#
# Time Complexity:
# Insert → O(1)
# Search → O(1)
# Delete → O(1)
#
# Using hash maps prevents the need to scan all slots or
# vehicles, making the system highly efficient.
# ------------------------------------------------------------
#
# Core Functionalities:
# - Add new parking slots
# - Allocate nearest available slot to vehicles
# - Remove vehicles and calculate parking fees
# - Display parking lot grid representation
# - Show parking occupancy status
#
# The combination of heaps and hash maps ensures efficient
# parking allocation and fast system operations.