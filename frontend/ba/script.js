function postCrop() {
    let crop = document.getElementById("cropName").value;
    let qty = document.getElementById("quantity").value;
    let price = document.getElementById("price").value;
    let location = document.getElementById("location").value;

    if (crop === "" || qty === "" || price === "" || location === "") {
        alert("Please fill all fields");
        return;
    }

    let list = document.getElementById("cropList");

    let item = document.createElement("li");
    item.innerHTML = `
        <b>${crop}</b><br>
        Quantity: ${qty} kg<br>
        Price: ₹${price}/kg<br>
        Location: ${location}
    `;

    list.appendChild(item);

    // Clear form
    document.getElementById("cropName").value = "";
    document.getElementById("quantity").value = "";
    document.getElementById("price").value = "";
    document.getElementById("location").value = "";
}
function openDashboard(role) {
    document.getElementById("loginPage").style.display = "none";
    document.getElementById("dashboard").style.display = "flex";

    if (role === "farmer") {
        alert("Welcome Farmer!");
    } else {
        alert("Welcome Buyer!");
    }
}
