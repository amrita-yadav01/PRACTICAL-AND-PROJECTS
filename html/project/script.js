function validateForm() {

    var name = document.getElementById("item_name").value;
    var contact = document.getElementById("contact").value;
    var email = document.getElementById("email").value;

    if (name == "") {
        alert("Item name is required");
        return false;
    }

    if (isNaN(contact) || contact.length != 10) {
        alert("Enter valid 10-digit contact number");
        return false;
    }

    var emailPattern = /^[^ ]+@[^ ]+\.[a-z]{2,3}$/;
    if (!email.match(emailPattern)) {
        alert("Enter valid email address");
        return false;
    }

    alert("Form submitted successfully!");
    return true;
}

function confirmDelete() {
    return confirm("Are you sure you want to delete this item?");
}