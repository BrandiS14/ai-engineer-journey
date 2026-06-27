shopping_cart = []

for i in range(5):
    item = input("Enter item name: ")
    shopping_cart.append(item)

print("\nYour Shopping cart")
print("--------------")

for index, shopping in enumerate(shopping_cart, start=1):
    print(index, shopping)


