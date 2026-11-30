import sys

def calculate_bill(litres, price):
    total = litres * price
    if total > 2000:
        discount = total * 0.05
    else:
        discount = 0
    final_amount = total - discount
    return total, discount, final_amount
def main():
    fuel = input("Enter fuel type (Petrol/Diesel): ")
    if fuel.lower() not in ["petrol", "diesel"]:
        sys.exit("Invalid fuel type")
    litres = float(input("Enter quantity in litres: "))
    price = float(input("Enter price per litre: "))
    total, discount, final_amount = calculate_bill(litres, price)
    print("\nFuel Type:", fuel)
    print("Quantity:", litres, "litres")
    print("Price per litre:", price)
    print("Total Fuel Cost:", total)
    print("Discount:", discount)
    print("Final Payable Amount:", final_amount)
if __name__ == "__main__":
    main()