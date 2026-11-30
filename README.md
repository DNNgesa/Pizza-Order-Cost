# Pizza Order Cost Calculator

A Python command-line application that calculates the total cost of a pizza order based on pizza size, number of additional toppings, and delivery distance.

## Pricing 

- **Pizza Size:**
  - Small: `$8.00`
  - Large: `$12.00`
- **Additional Toppings:** `$1.00` per topping
- **Delivery Fee:**
  - Pickup (`0` miles): `$0.00`
  - First `5` miles (`0.1` – `5` miles): `$2.00` flat fee
  - Beyond `5` miles: `$2.00` plus `$1.00` for each additional mile

## Problem-Solving Design

1. **Prompt the User for Inputs:**
   - Read pizza size (`small` or `large`), normalize text to lowercase.
   - Read number of additional toppings as an integer.
   - Read delivery distance in miles as a float (`0` for pickup).
2. **Determine Base Cost:**
   - Use `if-elif-else` conditional logic to assign `$8.00` for `small` or `$12.00` for `large`.
3. **Calculate Toppings Cost:**
   - Multiply the number of toppings by `$1.00`.
4. **Calculate Delivery Fee:**
   - If distance is `0` or less, set delivery fee to `$0.00`.
   - Else if distance is `5` miles or less, set delivery fee to `$2.00`.
   - Else calculate `$2.00 + (distance - 5) * $1.00`.
5. **Sum Total Cost:**
   - Add `base_cost + toppings_cost + delivery_fee`.
6. **Display Output:**
   - Format and print an itemized receipt using Python `f-strings`.

## How to Run

Ensure Python 3 is installed, then run the script from your terminal:

```bash
python pizza_order_cost.py
```

## Test Cases

| Scenario | Size | Toppings | Distance (mi) | Expected Total |
| :--- | :--- | :--- | :--- | :--- |
| Plain small pickup | `small` | `0` | `0` | `$8.00` |
| Standard local delivery | `small` | `2` | `4` | `$12.00` |
| Large order, long distance | `large` | `4` | `8` | `$21.00` |

## Example Output

Enter pizza size (small or large): large
Enter the number of additional toppings: 4
Enter the delivery distance in miles (0 for pickup): 8

--- Pizza Order Summary ---
Pizza Size (large): \$12.00
Toppings (4):      \$4.00
Delivery (8.0 mi):  \$5.00
---------------------------
Total Order Cost:     \$21.00
```