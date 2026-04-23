from parkinglot import ParkingLot
from enums import VehicleType

def main():

    pl = ParkingLot()

    initial_slots = [

    # Row 1
    (1, VehicleType.COMPACT, 5),
    (2, VehicleType.COMPACT, 6),
    (3, VehicleType.REGULAR, 7),
    (4, VehicleType.REGULAR, 8),
    (5, VehicleType.LARGE, 9),
    (6, VehicleType.LARGE, 10),

    # Row 2
    (7, VehicleType.COMPACT, 11),
    (8, VehicleType.COMPACT, 12),
    (9, VehicleType.REGULAR, 13),
    (10, VehicleType.REGULAR, 14),
    (11, VehicleType.LARGE, 15),
    (12, VehicleType.LARGE, 16),

    # Row 3
    (13, VehicleType.COMPACT, 17),
    (14, VehicleType.COMPACT, 18),
    (15, VehicleType.REGULAR, 19),
    (16, VehicleType.REGULAR, 20),
    (17, VehicleType.LARGE, 21),
    (18, VehicleType.LARGE, 22),

    # Row 4
    (19, VehicleType.COMPACT, 23),
    (20, VehicleType.COMPACT, 24),
    (21, VehicleType.REGULAR, 25),
    (22, VehicleType.REGULAR, 26),
    (23, VehicleType.LARGE, 27),
    (24, VehicleType.LARGE, 28)
]

    for s in initial_slots:
        pl.add_slot(*s)
        pl.display_grid()

    while True:

        print("\n--- PARKING SYSTEM ---")

        choice = input("Select (1:Park, 2:Remove, 3:Status, 4:Add Slot, 5:Exit): ")

        if choice == '1':

            v_num = input("Enter vehicle number: ")

            try:
                t_idx = int(input("Type (1:Compact, 2:Regular, 3:Large): "))
                est_time = int(input("Estimated duration (mins): "))

                pl.park_vehicle(v_num, VehicleType(t_idx), est_time)

            except ValueError:
                print("Invalid input")

        elif choice == '2':

            v_num = input("Vehicle number to remove: ")
            pl.remove_vehicle(v_num)

        elif choice == '3':

            pl.display_status()

        elif choice == '4':

            try:
                s_id = int(input("New Slot ID: "))
                dist = int(input("Distance: "))
                t_idx = int(input("Category (1:Compact,2:Regular,3:Large): "))

                pl.add_slot(s_id, VehicleType(t_idx), dist)

            except ValueError:
                print("Invalid input")

        elif choice == '5':

            print("Exiting System")
            pl.display_status()
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()


# This file acts as the entry point of the parking allocation
# system. It provides a simple command-line interface that
# allows users to interact with the ParkingLot system.
#
# Features available to the user:
# 1. Park a vehicle
# 2. Remove a vehicle
# 3. Display parking lot status
# 4. Add a new parking slot
# 5. Exit the system
#
# The program initializes a set of parking slots and then
# continuously runs in a loop, allowing multiple operations
# to be performed until the user chooses to exit.
#
# This file connects the user interface with the backend
# parking lot management logic.