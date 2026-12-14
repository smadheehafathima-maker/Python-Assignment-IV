
# Log File Analyzer

# Write log records
with open("log.txt", "w") as file:
    file.write("System started\n")
    file.write("User logged in\n")
    file.write("File opened\n")

print("Log file created successfully!")

# Read log records
print("\nExisting Log Records:")
with open("log.txt", "r") as file:
    print(file.read())

# Append a new record
with open("log.txt", "a") as file:
    file.write("User logged out\n")

# Display updated records
print("Updated Log Records:")
with open("log.txt", "r") as file:
    print(file.read())
