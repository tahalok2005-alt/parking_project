from enum import Enum

class VehicleType(Enum):
    COMPACT = 1
    REGULAR = 2
    LARGE = 3

# This file defines the VehicleType enumeration used in the
# parking allocation system.
#
# An Enum is used instead of plain numbers or strings so that
# vehicle categories are clearly defined and type-safe.
#
# Vehicle categories:
# 1 → COMPACT
# 2 → REGULAR
# 3 → LARGE
#
# These values are later used to determine which parking slots
# a vehicle can occupy. A vehicle can park in its own category
# or in a larger category slot.