<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Register</title>
</head>
<body>
    <?php
        if(isset($_POST["submit"])){
            $name = trim($_POST["name"]);
            $email = trim($_POST["email"]);
            $number = trim($_POST["num"]);
            $pwd = trim($_POST["pwd"]);
            $cpwd = trim($_POST["cpwd"]);    
        }


    ?>
    <form method = "post">
        <input type="text" placeholder= "Enter your name" name="name" require><br><br>
        <input type="text" placeholder = "Enter Email" name = "email" require><br><br>
        <input type="text" placeholder = "Mobile number" name = "num" require><br><br>
        <input type="text" placeholder = "Password" name = "pwd" require><br><br>
        <input type="text" placeholder = "Confirm Password" name = "cpwd" require><br><br>
        <input type="submit" name="submit"><br><br>   
    </form>
</body>
</html>