<?php
include "db.php";
$result = mysqli_query($conn, "SELECT * FROM items");
?>

<!DOCTYPE html>
<html>
<head>
    <title>View Items</title>
    <link rel="stylesheet" href="style.css">
    <script src="script.js"></script>
</head>
<body>

<div class="container">
<h2>Reported Items</h2>

<table>
<tr>
    <th>ID</th>
    <th>Type</th>
    <th>Name</th>
    <th>Location</th>
    <th>Contact</th>
    <th>Action</th>
</tr>

<?php
while ($row = mysqli_fetch_assoc($result)) {
    echo "<tr>";
    echo "<td>".$row['id']."</td>";
    echo "<td>".$row['item_type']."</td>";
    echo "<td>".$row['item_name']."</td>";
    echo "<td>".$row['location']."</td>";
    echo "<td>".$row['contact']."</td>";
    echo "<td><a href='delete.php?id=".$row['id']."' onclick='return confirmDelete()'>Delete</a></td>";
    echo "</tr>";
}
?>
</table>

</div>
</body>
</html>