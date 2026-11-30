def calculate_fuel_cost(litres, price):
    return litres * price
def main():
    fuel = input("Enter fuel type (Petrol/Diesel): ")
    litres = float(input("Enter quantity in litres: "))
    price = float(input("Enter price per litre: "))
    total = calculate_fuel_cost(litres, price)
    print("\nFuel Type:", fuel)
    print("Quantity:", litres, "litres")
    print("Price per litre:", price)
    print("Total Fuel Cost:", total)
if __name__ == "__main__":
    main()