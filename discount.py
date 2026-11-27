def calculate_discount():
    try:
        amount = float(input("Enter purchase amount (Rs.): "))
        if amount < 0:
            print("Purchase amount cannot be negative.")
            return
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return

    if amount < 2000:
        discount_rate = 0.05
    elif amount <= 5000:
        discount_rate = 0.10
    else:
        discount_rate = 0.15

    discount_amount = amount * discount_rate
    final_amount = amount - discount_amount

    print("\n--- Bill Summary ---")
    print(f"Purchase Amount : Rs. {amount:.2f}")
    print(f"Discount ({int(discount_rate * 100)}%)  : Rs. {discount_amount:.2f}")
    print(f"Final Amount    : Rs. {final_amount:.2f}")

if __name__ == "__main__":
    calculate_discount()