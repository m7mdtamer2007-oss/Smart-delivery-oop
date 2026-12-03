class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    @classmethod
    def copy_address(cls, other):
        if other is None:
            raise ValueError("Address cannot be None.")
        return cls(other.City, other.Street, other.BuildingNumber)

    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        if not isinstance(tracking_code, str) or not tracking_code.strip():
            raise ValueError("Tracking code cannot be empty.")
        self.__tracking_code = tracking_code
        self.Description = description
        self.Weight = weight
        self.__delivery_fee = 0
        self._set_delivery_fee(delivery_fee)
        self.Destination = destination

    @property
    def TrackingCode(self):
        return self.__tracking_code

    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if isinstance(value, str) and value.strip():
            self.__description = value
        else:
            raise ValueError("Description cannot be empty.")

    @property
    def Weight(self):
        return self.__weight

    @Weight.setter
    def Weight(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Weight must be greater than zero.")
        self.__weight = value

    @property
    def DeliveryFee(self):
        return self.__delivery_fee

    def _set_delivery_fee(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Delivery fee must be greater than zero.")
        self.__delivery_fee = value

    @property
    def Destination(self):
        return self.__destination

    @Destination.setter
    def Destination(self, value):
        if not isinstance(value, DeliveryAddress):
            raise ValueError("Destination must be a DeliveryAddress.")
        self.__destination = value

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        if isinstance(new_fee, (int, float)) and new_fee > 0:
            self._set_delivery_fee(new_fee)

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

    def __getitem__(self, index):
        if isinstance(index, int) and 0 <= index < len(self.__shipments):
            return self.__shipments[index]
        return None

    def __setitem__(self, index, value):
        if isinstance(index, int) and 0 <= index < len(self.__shipments):
            self.__shipments[index] = value

    def AddShipment(self, shipment):
        if not isinstance(shipment, Shipment):
            return False
        for i in range(len(self.__shipments)):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


def main():
    center = DeliveryCenter()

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
        shipment = Shipment(code, description, weight, fee, address)

        if center.AddShipment(shipment):
            print("Shipment added successfully.")
        else:
            print("Delivery Center is full.")

    print("\n--- All Shipments ---")
    for i in range(3):
        if center[i] is not None:
            center[i].PrintShipment()
            print()

    search_code = input("Enter a tracking code to search: ")
    found = False
    for i in range(10):
        shipment = center[i]
        if shipment is not None and shipment.TrackingCode.lower() == search_code.lower():
            print("\nShipment found:")
            shipment.PrintShipment()
            found = True
            break

    if not found:
        print("Shipment not found.")

    print("\n--- Address Copy Demonstration ---")
    original = DeliveryAddress("Cairo", "Tahrir Street", 15)
    copied = DeliveryAddress.copy_address(original)
    copied.City = "Alexandria"
    copied.Street = "Corniche Street"
    copied.BuildingNumber = 20
    print("Original Address:", original.GetFullAddress())
    print("Copied Address:", copied.GetFullAddress())


if __name__ == "__main__":
    main()
