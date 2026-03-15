#definition of variable for correcto funtion 

print("\n---------------- Welcome to the Store-------------------")

sales_list = []

def register():
    # definition of funtions
    product = input("Enter product name: ")
    quantity = int(input("Enter product quantity: "))
    price = int( input("Enter price product: "))
    total = price * quantity
    
    N = {
     
     "product": product,
     "quantity" : quantity,
     "price": price,
     "total": total  
    }
    sales_list.append(N)
    
continuar = "y"
while continuar == "y":
    register()
    continuar = input("Do you to add another sale(y/n): ").lower()
    
if  continuar == "n":
        print( "Thank you for you purchse, see you later")
elif continuar != "y":
        print("please, Respond with 'y' o 'n'. ")
   
print("\n ------------------- Resume of the Sale ------------------")

total_day = 0 

for N in sales_list:
    print(f"product: {N['product']}")
    print(f"quantity: {N['quantity']}")
    print(f"price: {N['price']}")
    print(f"total: {N['total']}")
    
    total_day += N["total"]
    print(f"Total recount of the day: {total_day}")
    print("\n------------------------------------------")
