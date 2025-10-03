from js import document

# Info
restaurant_name = "Duo Brew Café"
owner_name = "Simrat Kaur"
year_established = 2018

# Products
products = ["Cappuccino", "Chocolate Cake", "Club Sandwich", "Lemonade", "Bottled Water"]
prices = [120, 90, 150, 40, 25]

# Hours
hours = ("9:00 AM", "9:00 PM")

# Order type
delivery = False
takeaway = True

# Allergens
allergens = ["dairy", "eggs", "gluten"]

# Fill homepage
document.getElementById("name1").innerHTML = restaurant_name
document.getElementById("owner").innerHTML = f"Owner: {owner_name}"
document.getElementById("since").innerHTML = f"Since {year_established}"

for i, p in enumerate(products, start=1):
    document.getElementById(f"prod{i}").innerHTML = p
    document.getElementById(f"price{i}").innerHTML = f"{prices[i-1]}"

document.getElementById("openingHours").innerHTML = f"Open: {hours[0]} - {hours[1]}"

if delivery:
    document.getElementById("orderType").innerHTML = "Delivery Available"
elif takeaway:
    document.getElementById("orderType").innerHTML = "Takeaway Available"
else:
    document.getElementById("orderType").innerHTML = "Dine-in Only"

badges = " ".join([f"<span class='badge bg-warning text-dark'>{a}</span>" for a in allergens])
document.getElementById("allergen-list").innerHTML = badges



