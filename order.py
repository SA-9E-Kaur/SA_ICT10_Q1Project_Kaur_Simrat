from js import document

def create_order(e):
    # Get item checkboxes
    item1 = document.getElementById("item1")
    item2 = document.getElementById("item2")
    item3 = document.getElementById("item3")
    item4 = document.getElementById("item4")
    item5 = document.getElementById("item5")

    # Compute total
    total = (float(item1.value) * item1.checked +
             float(item2.value) * item2.checked +
             float(item3.value) * item3.checked +
             float(item4.value) * item4.checked +
             float(item5.value) * item5.checked)

    # Get customer details
    name = document.getElementById("customer").value
    address = document.getElementById("address").value
    number = document.getElementById("contact_number").value

    # Show summary
    document.getElementById("order_output1").innerHTML = f"Customer: {name}"
    document.getElementById("order_output2").innerHTML = f"Address: {address}"
    document.getElementById("order_output3").innerHTML = f"Contact: {number}"
    document.getElementById("show").innerHTML = f"Total: ₱{total:.2f}"


def reset_order(e):
    # Clear text fields
    document.getElementById("customer").value = ""
    document.getElementById("address").value = ""
    document.getElementById("contact_number").value = ""

    # Uncheck all checkboxes
    for i in range(1, 6):
        document.getElementById(f"item{i}").checked = False

    # Clear outputs
    document.getElementById("order_output1").innerHTML = ""
    document.getElementById("order_output2").innerHTML = ""
    document.getElementById("order_output3").innerHTML = ""
    document.getElementById("show").innerHTML = ""






