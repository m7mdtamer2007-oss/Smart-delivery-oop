
class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    # Copy Constructor Equivalent
    @classmethod
    def copy_address(cls, other):
        if other is None:
            raise ValueError("Address cannot be None.")

        return cls(other.City, other.Street, other.BuildingNumber)

    # Get Full Address
    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


class Shipment:
    def __init__(self, tracking_code, description,
                 weight, delivery_fee, destination):

        if not tracking_code or not tracking_code.strip():
            raise ValueError("Tracking code cannot be empty.")

        if destination is None:
            raise ValueError("Destination cannot be None.")

        self.__tracking_code = tracking_code
        self.Description = description
        self.Weight = weight
        self.__delivery_fee = 0
        self.DeliveryFee = delivery_fee
        self.Destination = destination

    # TrackingCode: Read Only
    @property
    def TrackingCode(self):
        return self.__tracking_code

    # Description: Read / Write with Validation
    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if isinstance(value, str) and value.strip():
            self.__description = value
        else:
            raise ValueError("Description cannot be empty.")

    # Weight: Read / Write with Validation
    @property
    def Weight(self):
        return self.__weight

    @Weight.setter
    def Weight(self, value):
        if value > 0:
            self.__weight = value
        else:
            raise ValueError("Weight must be greater than zero.")

    # DeliveryFee: Public Getter, Private Setter
    @property
    def DeliveryFee(self):
        return self.__delivery_fee

    @DeliveryFee.setter
    def DeliveryFee(self, value):
        if value > 0:
            self.__delivery_fee = value
        else:
            raise ValueError("Delivery fee must be greater than zero.")

    # Destination
    @property
    def Destination(self):
        return self.__destination

    @Destination.setter
    def Destination(self, value):
        if value is not None:
            self.__destination = value
        else:
            raise ValueError("Destination cannot be None.")

    # Calculated Property
    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    # Update Delivery Fee
    def UpdateDeliveryFee(self, new_fee):
        if new_fee > 0:
            self.__delivery_fee = new_fee

    # Print Shipment Information
    def PrintShipment(self):
        print("--- Tracking Code:", self.TrackingCode)
        print("Description:", self.Description)
        print("Weight:", self.Weight, "KG")
        print("Delivery Fee:", self.DeliveryFee, "EGP")
        print("Destination:", self.Destination.GetFullAddress())
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    # Indexer Equivalent
    def __getitem__(self, index):
        if 0 <= index < len(self.__shipments):
            return self.__shipments[index]

        return None

    def __setitem__(self, index, value):
        if 0 <= index < len(self.__shipments):
            self.__shipments[index] = value

    # Add Shipment
    def AddShipment(self, shipment):
        if shipment is None:
            return False

        for i in range(len(self.__shipments)):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True

        return False


def main():
    center = DeliveryCenter()

    # Read Three Shipments
    for i in range(3):
        print(f"\nEnter Shipment {i + 1} Data")

        code = input("Tracking Code: ")
        description = input("Description: ")

        weight = float(input("Weight: "))
        fee = float(input("Delivery Fee: "))

        city = input("City: ")
        street = input("Street: ")
        building = int(input("Building Number: "))

        address = DeliveryAddress(city, street, building)

        shipment = Shipment(
            code, description, weight, fee, address
        )

        if center.AddShipment(shipment):
            print("\nShipment added successfully.")
        else:
            print("\nDelivery Center is full.")

    # Print All Shipments Using Indexer
    print("\n--- All Shipments ---")

    for i in range(3):
        if center[i] is not None:
            center[i].PrintShipment()
            print()

    # Search Shipment
    search_code = input("Enter a tracking code to search: ")

    found = False

    for i in range(10):
        if (center[i] is not None and
            center[i].TrackingCode.casefold() == search_code.casefold()):

            print("\nShipment found:")
            center[i].PrintShipment()

            found = True
            break

    if not found:
        print("Shipment not found.")

    # Demonstrate DeliveryAddress Copy Behavior
    print("\n--- Address Copy Demonstration ---")

    original = DeliveryAddress(
        "Cairo", "Tahrir Street", 15
    )

    copy = DeliveryAddress.copy_address(original)

    copy.City = "Alexandria"
    copy.Street = "Corniche Street"
    copy.BuildingNumber = 20

    print("Original Address:", original.GetFullAddress())
    print("Copied Address:", copy.GetFullAddress())


if __name__ == "__main__":
    main()
