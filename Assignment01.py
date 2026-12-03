
using System;

class DeliveryAddress
{
    public string City { get; set; }
    public string Street { get; set; }
    public int BuildingNumber { get; set; }

    // Main Constructor
    public DeliveryAddress(string city, string street, int buildingNumber)
    {
        City = city;
        Street = street;
        BuildingNumber = buildingNumber;
    }

    // Copy Constructor
    public DeliveryAddress(DeliveryAddress other)
    {
        if (other == null)
            throw new ArgumentNullException(nameof(other));

        City = other.City;
        Street = other.Street;
        BuildingNumber = other.BuildingNumber;
    }

    // Get Full Address
    public string GetFullAddress()
    {
        return $"{BuildingNumber} {Street}, {City}";
    }
}

class Shipment
{
    private string trackingCode;
    private string description;
    private double weight;
    private double deliveryFee;

    // TrackingCode: Read Only
    public string TrackingCode
    {
        get { return trackingCode; }
    }

    // Description: Read / Write with Validation
    public string Description
    {
        get { return description; }
        set
        {
            if (!string.IsNullOrWhiteSpace(value))
                description = value;
            else
                throw new ArgumentException("Description cannot be empty.");
        }
    }

    // Weight: Read / Write with Validation
    public double Weight
    {
        get { return weight; }
        set
        {
            if (value > 0)
                weight = value;
            else
                throw new ArgumentException("Weight must be greater than zero.");
        }
    }

    // DeliveryFee: Public Getter, Private Setter
    public double DeliveryFee
    {
        get { return deliveryFee; }
        private set
        {
            if (value > 0)
                deliveryFee = value;
            else
                throw new ArgumentException("Delivery fee must be greater than zero.");
        }
    }

    // Destination
    public DeliveryAddress Destination { get; set; }

    // Calculated Property
    public double EstimatedCost
    {
        get { return DeliveryFee + (Weight * 5); }
    }

    // Constructor
    public Shipment(string trackingCode, string description,
                    double weight, double deliveryFee,
                    DeliveryAddress destination)
    {
        if (string.IsNullOrWhiteSpace(trackingCode))
            throw new ArgumentException("Tracking code cannot be empty.");

        if (destination == null)
            throw new ArgumentNullException(nameof(destination));

        this.trackingCode = trackingCode;
        Description = description;
        Weight = weight;
        DeliveryFee = deliveryFee;
        Destination = destination;
    }

    // Update Delivery Fee
    public void UpdateDeliveryFee(double newFee)
    {
        if (newFee > 0)
            DeliveryFee = newFee;
    }

    // Print Shipment Information
    public void PrintShipment()
    {
        Console.WriteLine("--- Tracking Code: " + TrackingCode);
        Console.WriteLine("Description: " + Description);
        Console.WriteLine("Weight: " + Weight + " KG");
        Console.WriteLine("Delivery Fee: " + DeliveryFee + " EGP");
        Console.WriteLine("Destination: " + Destination.GetFullAddress());
        Console.WriteLine("Estimated Cost: " + EstimatedCost + " EGP");
    }
}

class DeliveryCenter
{
    private Shipment[] shipments = new Shipment[10];

    // Indexer
    public Shipment this[int index]
    {
        get
        {
            if (index >= 0 && index < shipments.Length)
                return shipments[index];

            return null;
        }

        set
        {
            if (index >= 0 && index < shipments.Length)
                shipments[index] = value;
        }
    }

    // Add Shipment
    public bool AddShipment(Shipment shipment)
    {
        if (shipment == null)
            return false;

        for (int i = 0; i < shipments.Length; i++)
        {
            if (shipments[i] == null)
            {
                shipments[i] = shipment;
                return true;
            }
        }

        return false;
    }
}

class Program
{
    static void Main(string[] args)
    {
        DeliveryCenter center = new DeliveryCenter();

        // Read Three Shipments
        for (int i = 0; i < 3; i++)
        {
            Console.WriteLine("\nEnter Shipment " + (i + 1) + " Data");

            Console.Write("Tracking Code: ");
            string code = Console.ReadLine();

            Console.Write("Description: ");
            string description = Console.ReadLine();

            Console.Write("Weight: ");
            double weight = Convert.ToDouble(Console.ReadLine());

            Console.Write("Delivery Fee: ");
            double fee = Convert.ToDouble(Console.ReadLine());

            Console.Write("City: ");
            string city = Console.ReadLine();

            Console.Write("Street: ");
            string street = Console.ReadLine();

            Console.Write("Building Number: ");
            int building = Convert.ToInt32(Console.ReadLine());

            DeliveryAddress address =
                new DeliveryAddress(city, street, building);

            Shipment shipment =
                new Shipment(code, description, weight, fee, address);

            if (center.AddShipment(shipment))
                Console.WriteLine("\nShipment added successfully.");
            else
                Console.WriteLine("\nDelivery Center is full.");
        }

        // Print All Shipments Using Indexer
        Console.WriteLine("\n--- All Shipments ---");

        for (int i = 0; i < 3; i++)
        {
            if (center[i] != null)
            {
                center[i].PrintShipment();
                Console.WriteLine();
            }
        }

        // Search Shipment
        Console.Write("Enter a tracking code to search: ");
        string searchCode = Console.ReadLine();

        bool found = false;

        for (int i = 0; i < 10; i++)
        {
            if (center[i] != null &&
                center[i].TrackingCode.Equals(
                    searchCode, StringComparison.OrdinalIgnoreCase))
            {
                Console.WriteLine("\nShipment found:");
                center[i].PrintShipment();

                found = true;
                break;
            }
        }

        if (!found)
            Console.WriteLine("Shipment not found.");

        // Demonstrate DeliveryAddress Copy Behavior
        Console.WriteLine("\n--- Address Copy Demonstration ---");

        DeliveryAddress original =
            new DeliveryAddress("Cairo", "Tahrir Street", 15);

        DeliveryAddress copy = new DeliveryAddress(original);

        copy.City = "Alexandria";
        copy.Street = "Corniche Street";
        copy.BuildingNumber = 20;

        Console.WriteLine("Original Address: " +
            original.GetFullAddress());

        Console.WriteLine("Copied Address: " +
            copy.GetFullAddress());

        Console.ReadKey();
    }
}
