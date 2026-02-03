# when the port is already used error.

netstat -ano | findstr :8080
    -> confirm waht service use it

taskkill /PID 12345 /F
    -> kill the process
