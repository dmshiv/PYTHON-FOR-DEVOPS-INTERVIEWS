error_count = 0

try:
    with open("app.log", "r") as file:
        for line in file: #reads line by line 

#data = file.readlines() loads entire file into memory at once and bad 


            if "ERROR" in line:
                error_count += 1

    print(f"Total ERROR lines: {error_count}")

except FileNotFoundError:
    print("Log file not found!")

except Exception as e:
    print(f"Unexpected error: {e}")