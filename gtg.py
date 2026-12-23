menu = {"pizza": 100, "burger": 80, "salad": 60}
available={"pizza":5, "burger":10, "salad":8}
cart=[]
total=0
print("-----------MENU-------------")
for key,value in menu.items():
    print(f"{key:10}: ₹{value}")
print("----------------------------")    
for key,value in available.items():
    print(f"{key:10}: {value}")
print("----------------------------")
while True:
    food = input ("Enter the food item you want to order (q to quit):").lower()
   
    if food == 'q':
        break
    elif food not in menu.keys():
        print("Required food item is not available")
    elif menu.get(food) is not None:
        quan= int(input("Enter the Quantity:"))
        if quan>available[food]:
            print(f"{food} is out of stock")
        else:
            cart.append(food)
            total=total+quan*menu[food]
print("---------YOUR-ORDER---------")
for food in cart:
    print(f"{food:10}:₹{menu[food]}")
print(f"Total amount: ₹{total}")
print("----------------------------")
  