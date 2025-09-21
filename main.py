from pyscript import document, display

store_name = "Rocche Carbonara" #This dada type is string
owner = 'Cristina Hsu' #String
year_founded = 2025 #Int

display(store_name, target="storeName") 
display(f"Owner: {owner}", target="ownerName")
display(f"Est: {year_founded}", target="yearFounded")

product_list = ["Spaghetti", "Fettuccine", "Pennie", "Linguine", "Fileja" ] #List
price_list = [12.99,14.99,13.99,15.99,16.99] #List

#Display each item manually
display(product_list[0], target="product0")
display (f"₱{price_list[0]:.2f}", target="price0")

display(product_list[1], target="product1")
display (f"₱{price_list[1]:.2f}", target="price1")

display(product_list[2], target="product2")
display (f"₱{price_list[2]:.2f}", target="price2")

display(product_list[3], target="product3")
display (f"₱{price_list[3]:.2f}", target="price3")

display(product_list[4], target="product4")
display (f"₱{price_list[4]:.2f}", target="price4")

dine_in_available = True
display(f"Dine-In Available: {dine_in_available}", target="dineStatus")


def adding_numbers(e): #e for event handling
  num1 = float(document.getElementById("input1").value)
  num2 = float(document.getElementById("input2").value)
  result = num1 + num2

  display(result, target="output1") 