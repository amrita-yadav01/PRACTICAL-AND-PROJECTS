<?php
include "db.php";

$item_type = $_POST['item_type'];
$item_name = $_POST['item_name'];
$category = $_POST['category'];
$location = $_POST['location'];
$item_date = $_POST['item_date'];
$contact = $_POST['contact'];
$email = $_POST['email'];
$description = $_POST['description'];

$query = "INSERT INTO items VALUES (
    '',
    '$item_type',
    '$item_name',
    '$category',
    '$location',
    '$item_date',
    '$contact',
    '$email',
    '$description'
)";

mysqli_query($conn, $query);

echo "<script>alert('Item reported successfully');window.location='view.php';</script>";
?>