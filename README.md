# ParkOS — Smart Parking Allocation System
### ADSA Project

---

## Project Overview

ParkOS is a parking lot management system built as an ADSA project demonstrating efficient data structure usage:

- **Min-Heap (heapq)** — always allocates the nearest available slot in O(log n)
- **Hash Maps (dict)** — O(1) lookup for vehicle assignments, slot data, and billing

---

## Project Structure

```
parking_project/
├── index.html          ← Frontend (open in browser)
├── backend/
│   ├── server.py       ← Flask REST API
│   ├── parkinglot.py   ← Core logic (Min-Heap + HashMaps)
│   ├── models.py       ← Data classes (ParkingSlot, Vehicle)
│   ├── enums.py        ← VehicleType enum
│   ├── main.py         ← CLI version (original)
│   └── requirements.txt
└── README.md
```

---

## How to Run

### 1. Install dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Start the backend server

```bash
python server.py
```

The server runs at `http://localhost:5000`

### 3. Open the frontend

Open `index.html` in any browser. The UI connects to the backend automatically.

> If you see a red connection banner, make sure `server.py` is running.

---

## Features

| Feature | Description |
|---|---|
| **Park Vehicle** | Assigns nearest available compatible slot using Min-Heap |
| **Remove Vehicle** | Calculates parking fee and frees the slot |
| **Live Grid** | Visual parking layout that updates every 5 seconds |
| **Availability Bars** | Real-time slot availability per vehicle category |
| **Add Slot** | Dynamically expand the parking lot |
| **Activity Log** | Timestamped history of all operations |
| **Click-to-Checkout** | Click any occupied slot on the grid to pre-fill the remove form |

---

## Data Structures Used

### Min-Heap
Used to store available slots sorted by distance from the entrance.
- Insert: O(log n)
- Get nearest: O(1)
- Remove nearest: O(log n)

### Hash Maps
- `active_assignments`: vehicle_number → ParkingSlot
- `vehicle_data`: vehicle_number → Vehicle
- `all_slots`: slot_id → ParkingSlot
- All operations: O(1)

---

## Parking Rules

- A **Compact** vehicle can park in Compact, Regular, or Large slots
- A **Regular** vehicle can park in Regular or Large slots
- A **Large** vehicle can only park in Large slots
- The system always picks the **nearest** valid slot

---

## Billing

- Compact: $10/hour
- Regular: $20/hour
- Large: $30/hour
- Minimum charge: 1 hour
