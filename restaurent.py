orders=[]
def take_order():
    print("\n----add order")
    customer_name=input("enter you customer name:")
    table_number=input("enter table number")
    food_item=input("enter food_item")
    quantity=input("enter your quantity of food")
    price=input("enter price per item")

    total_price=quantity*total_price
    order={
        "customer namer":customer_name,
        "table_number":table_number,
        "food_item":food_item,
        "quantity":quantity,
        "price":price,
        "total_price": total_price




    }
    orders.append(order)

def show_all_orders():
    print("\n--- All Orders ---")

    if len(orders) == 0:
        print("No order data found.")
    else:
        count = 1
        for order in orders:
            print("\nOrder", count)
            print("Customer Name :", order["customer_name"])
            print("Table Number  :", order["table_number"])
            print("Food Item     :", order["food_item"])
            print("Quantity      :", order["quantity"])
            print("Price         :", order["price"])
            print("Total Price   :", order["total_price"])
            count = count + 1
def search_item():
    print("\n ---serach order----")
    serach_table=input("enter your number to serach")
    found=False
    for order in orders:
        if order["table_number"]==serach_table:
            print("\order found")
            print("customer name",order["customer_name"])
            print("table number",order["table number"])
            print("food item",order["food_item"])
            print("quantity",order["quantity"])
            print("price",order["price"])
            print("total_price",order["total_price"])
            if found==False:
                print("order is not found")
def update_order():
    print("\n-------updat item-------")
    update_table=input("update your table")
    found=False
    for order in orders:
        if order["tabel_name"]==update_table:
            print("order update")
            print("customer name",order["customer_name"])
            print("table number",order["table_number"])
            print("table_number",order["food_item"])
            print("food_item",order["food_item"])
            print("quantity",order["quantity"])
            print("price",order["quantity"])
            print("total_price",order["total_price"])
            print("enter a new information")

            new_customer_name=input("enter a new customer")
            new_food_item=input("enter new item:")
            new_quantity=input("enter new quantity")
            new_price=float("enter new price per item")
            order["customer_name"]=new_customer_name
            order["food_item"]=new_food_item
            order["quantity"]=new_quantity
            order["price"]=new_price
            print("new order is created")
            found=True
            break
        if found==False:
            print("order not found")
def delete_order():
    print("\n ---delete order-----")
    delete_tabele=input("enter deleted order table")
    found=False
    for order in orders:
        if order["table number"]==delete_tabele:
            order.remove(order)
            print("order deleted sucessfully")
            found=True
            break
        if found==False:
            print("order not fouund")
def menu():
    while True:
        print("\n========== Restaurant Management System ==========")
        print("1. Add Order")
        print("2. Show All Orders")
        print("3. Search Order")
        print("4. Update Order")
        print("5. Delete Order")
        print("6. Exit")
        choice=input("enter your choice")
        if choice=="1":
            take_order()
        elif choice=="2":
            show_all_orders()
        elif choice=="3":
            search_item()
        elif choice=="4":
            update_order()
        elif choice=="5":
            delete_order()
        elif choice=="6":
            print("prohram closed")
            break
        else:
            print("invalid choice.please try again")

menu()

            




    



    

