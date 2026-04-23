from flask import Flask, request, jsonify
from flask_cors import CORS
from parkinglot import ParkingLot
from enums import VehicleType

app = Flask(__name__)
CORS(app)

pl = ParkingLot()

# Seed initial slots
initial_slots = [
    (1, VehicleType.COMPACT, 5),  (2, VehicleType.COMPACT, 6),
    (3, VehicleType.REGULAR, 7),  (4, VehicleType.REGULAR, 8),
    (5, VehicleType.LARGE, 9),    (6, VehicleType.LARGE, 10),
    (7, VehicleType.COMPACT, 11), (8, VehicleType.COMPACT, 12),
    (9, VehicleType.REGULAR, 13), (10, VehicleType.REGULAR, 14),
    (11, VehicleType.LARGE, 15),  (12, VehicleType.LARGE, 16),
    (13, VehicleType.COMPACT, 17),(14, VehicleType.COMPACT, 18),
    (15, VehicleType.REGULAR, 19),(16, VehicleType.REGULAR, 20),
    (17, VehicleType.LARGE, 21),  (18, VehicleType.LARGE, 22),
    (19, VehicleType.COMPACT, 23),(20, VehicleType.COMPACT, 24),
    (21, VehicleType.REGULAR, 25),(22, VehicleType.REGULAR, 26),
    (23, VehicleType.LARGE, 27),  (24, VehicleType.LARGE, 28),
]
for s in initial_slots:
    pl.add_slot(*s)


def slot_to_dict(slot):
    vehicle_num = None
    for vn, s in pl.active_assignments.items():
        if s.slot_id == slot.slot_id:
            vehicle_num = vn
            break
    return {
        "slot_id": slot.slot_id,
        "slot_type": slot.slot_type.name,
        "distance": slot.distance,
        "is_occupied": slot.is_occupied,
        "vehicle_number": vehicle_num
    }


@app.route("/api/status", methods=["GET"])
def status():
    slots = [slot_to_dict(s) for s in pl.all_slots.values()]
    slots.sort(key=lambda x: x["slot_id"])
    total = len(pl.all_slots)
    occupied = len(pl.active_assignments)
    avail = {
        "COMPACT": len(pl.available_slots[VehicleType.COMPACT]),
        "REGULAR": len(pl.available_slots[VehicleType.REGULAR]),
        "LARGE": len(pl.available_slots[VehicleType.LARGE]),
    }
    return jsonify({"slots": slots, "total": total, "occupied": occupied, "available": avail})


@app.route("/api/park", methods=["POST"])
def park():
    data = request.json
    vehicle_number = data.get("vehicle_number")
    vehicle_type = int(data.get("vehicle_type"))
    est_duration = int(data.get("est_duration"))

    if vehicle_number in pl.active_assignments:
        return jsonify({"success": False, "message": f"Vehicle {vehicle_number} is already parked."})

    eligible_types = [t for t in VehicleType if t.value >= vehicle_type]
    best_slot = None
    chosen_type = None
    for t in eligible_types:
        if pl.available_slots[t]:
            nearest = pl.available_slots[t][0]
            if best_slot is None or nearest.distance < best_slot.distance:
                best_slot = nearest
                chosen_type = t

    if not best_slot:
        return jsonify({"success": False, "message": "No suitable slots available."})

    import heapq, time
    from models import Vehicle
    heapq.heappop(pl.available_slots[chosen_type])
    best_slot.is_occupied = True
    vehicle = Vehicle(vehicle_number, VehicleType(vehicle_type), est_duration)
    pl.active_assignments[vehicle_number] = best_slot
    pl.vehicle_data[vehicle_number] = vehicle

    return jsonify({
        "success": True,
        "message": f"Vehicle {vehicle_number} parked in Slot {best_slot.slot_id}",
        "slot_id": best_slot.slot_id,
        "slot_type": best_slot.slot_type.name
    })


@app.route("/api/remove", methods=["POST"])
def remove():
    data = request.json
    vehicle_number = data.get("vehicle_number")

    if vehicle_number not in pl.active_assignments:
        return jsonify({"success": False, "message": "Vehicle not found."})

    import heapq, time
    slot = pl.active_assignments.pop(vehicle_number)
    vehicle = pl.vehicle_data.pop(vehicle_number)

    elapsed_mins = (time.time() - vehicle.entry_time) / 60
    hours = max(1, elapsed_mins / 60)
    fee = hours * pl.hourly_rate[vehicle.vehicle_type]

    slot.is_occupied = False
    heapq.heappush(pl.available_slots[slot.slot_type], slot)

    return jsonify({
        "success": True,
        "message": f"Vehicle {vehicle_number} removed from Slot {slot.slot_id}",
        "slot_id": slot.slot_id,
        "fee": round(fee, 2),
        "currency": "₹"
    })


@app.route("/api/add_slot", methods=["POST"])
def add_slot():
    data = request.json
    slot_id = int(data.get("slot_id"))
    slot_type = int(data.get("slot_type"))
    distance = int(data.get("distance"))

    if slot_id in pl.all_slots:
        return jsonify({"success": False, "message": f"Slot ID {slot_id} already exists."})

    from models import ParkingSlot
    new_slot = ParkingSlot(distance=distance, slot_id=slot_id, slot_type=VehicleType(slot_type))
    pl.all_slots[slot_id] = new_slot
    import heapq
    heapq.heappush(pl.available_slots[VehicleType(slot_type)], new_slot)

    return jsonify({"success": True, "message": f"Slot {slot_id} added successfully."})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
