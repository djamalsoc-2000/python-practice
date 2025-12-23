product = ("sneakers",79.98,3)
product2=("shirts",29.34,5)
product3=("pants",10.54,9)
print(product,product2,product3)

listproduct=[product,product2,product3]
for item in listproduct:
    name,price,quantity=item
    print(f"Name of item: {name}, Price: {price}, Quantity: {quantity}")