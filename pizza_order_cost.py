pizza_size = input("Enter pizza size (small or large): ").strip().lower()
num_toppings = int(input("Enter the number of additional toppings: "))
delivery_miles = float(input("Enter the delivery distance in miles (0 for pickup): "))

if pizza_size == "small":
    base_cost = 8.00
elif pizza_size == "large":
    base_cost = 12.00
else:
    print("Invalid pizza size entered. Defaulting to a small pizza ($8.00).")
    base_cost = 8.00

toppings_cost = num_toppings * 1.00

if delivery_miles <= 0:
    delivery_fee = 0.00
elif delivery_miles <= 5:
    delivery_fee = 2.00
else:
    delivery_fee = 2.00 + ((delivery_miles - 5) * 1.00)

total_cost = base_cost + toppings_cost + delivery_fee

print("\n--- Pizza Order Summary ---")
print(f"Pizza Size ({pizza_size}): ${base_cost:.2f}")
print(f"Toppings ({num_toppings}):      ${toppings_cost:.2f}")
print(f"Delivery ({delivery_miles} mi):  ${delivery_fee:.2f}")
print("---------------------------")
print(f"Total Order Cost:     ${total_cost:.2f}")
