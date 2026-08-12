import time

class ParkingLot:
    def __init__(self, capacity):
        self.capacity = capacity
        self.slots = {}
        self.rate_per_hour = 20

    def vehicle_entry(self, plate):
        if len(self.slots) < self.capacity:
            self.slots[plate] = time.time()
            print(f"Vehicle {plate} entered.")
        else:
            print("Parking Full.")

    def vehicle_exit(self, plate):
        if plate in self.slots:
            in_time = self.slots.pop(plate)
            duration = (time.time() - in_time) / 3600  # in hours
            fee = round(duration * self.rate_per_hour, 2)
            print(f"Vehicle {plate} exited. Fee: ₹{fee}")
        else:
            print("Vehicle not found.")

    def available_slots(self):
        print(f"Available slots: {self.capacity - len(self.slots)}")

# Example usage
lot = ParkingLot(5)

while True:
    print("\n1. Entry\n2. Exit\n3. Available Slots\n4. Exit App")
    choice = input("Enter choice: ")
    if choice == '1':
        lot.vehicle_entry(input("Enter vehicle number: "))
    elif choice == '2':
        lot.vehicle_exit(input("Enter vehicle number: "))
    elif choice == '3':
        lot.available_slots()
    elif choice == '4':
        break
