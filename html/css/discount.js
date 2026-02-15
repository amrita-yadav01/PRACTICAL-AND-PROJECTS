
// Amount ≥ ₹5000 → 20% discount
// Amount ≥ ₹3000 and < ₹5000 → 10% discount
// Amount < ₹3000 → No discount
// Uses operators to calculate discount
// Uses control flow statements to decide discount rate
// Displays:
// Original amount
// Discount amount
// Final payable amount
function caldis() {
    let price = document.getElementById("price").value;

    if (price === "") {
        document.getElementById("result").innerHTML = "Please enter amount";
        return;
    }

    let discount = price * 0.1;   // 10% discount
    let finalPrice = price - discount;

    document.getElementById("result").innerHTML =
        "Discount: ₹" + discount + "<br>Final Price: ₹" + finalPrice;
}

