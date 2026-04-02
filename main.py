#Practice2 Café Bill Variant D
#TaskD1

name = input("Enter customer name: ")

subtotal = 0
itemcount = 0

while True:
 item = input("Enter item name (or 'done' to finish): ")

 if item.lower() == "done":
   break
 
 price = float(input("Enter price: "))
 subtotal+=price
 itemcount+=1
 

print("\nCustomer: " , name.upper())
print("Items: " , itemcount)
print("Subtotal: " , subtotal , "KZT")

#TaskD2

hour = int(input("\nEnter current hour: "))

if 6<=hour<12:
  discountrate = 0.10
  label = "Morning discount"
elif 12<=hour<17:
  discountrate = 0.0
  label = "No discount"
elif 17<=hour<22:
  discountrate = 0.05
  label= "Evening discount: "
else:
  print("Closed")
  discountrate =  None

discount = 0
if discountrate is not None:
    discount = subtotal * discountrate
    afterdiscount = subtotal - discount
    tip = afterdiscount * 0.10
    total = afterdiscount + tip

    print( "\n" + "-"*30)
    print("Time period :", label)
    print("Discount :", discount, "KZT")
    print("Tip (10%) :", tip, "KZT")
    print("Total :", total, "KZT")
    print("-"*30)

#TaskD3

print("Name uppercase: ", name.upper())
print("Name lowercase: ", name.lower())
print("Name length: " , len(name))

if name[0].upper() == 'A' or name[0].upper() == 'S':
 print("VIP customer")
else: 
  print("Regular customer")

   


