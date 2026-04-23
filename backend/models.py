import time
from dataclasses import dataclass, field
from enums import VehicleType

@dataclass(order=True)
class ParkingSlot:
    distance: int
    slot_id: int = field(compare=False)
    slot_type: VehicleType = field(compare=False)
    is_occupied: bool = field(default=False, compare=False)

@dataclass
class Vehicle:
    vehicle_number: str
    vehicle_type: VehicleType
    est_duration: int
    entry_time: float = field(default_factory=time.time)


# This file contains the core data structures used in the
# parking system.
#
# ParkingSlot:
# Represents an individual parking slot in the parking lot.
# It stores:
# - slot_id : unique identifier for the slot
# - slot_type : vehicle category the slot supports
# - distance : distance from entrance (used for prioritization)
# - is_occupied : indicates whether the slot is currently used
#
# The 'order=True' option allows ParkingSlot objects to be
# compared and sorted automatically by distance. This enables
# the use of a Min-Heap to always pick the nearest slot.
#
# Vehicle:
# Represents a vehicle entering the parking lot. It stores
# the vehicle number, vehicle type, estimated parking time,
# and entry time for billing calculations.