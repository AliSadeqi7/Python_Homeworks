
import json
import os


filename = "config.json"

default_config = {
    "application_name": "Student Management System",
    "version": "1.0",
    "settings": {
        "theme": "light",
        "language": "English",
        "notifications": True,
        "max_students": 100
    }
}

if os.path.exists(filename):

    with open(filename, "r", encoding="utf-8") as file:
        config = json.load(file)

    print("Configuration loaded successfully!")

else:

    config = default_config.copy()

    print("Configuration file not found!")
    print("Using default configuration.")


# Step 4: Display application information
print("\n===== APPLICATION INFORMATION =====")

print("Application Name:", config["application_name"])
print("Version:", config["version"])


# Step 5: Read nested settings
print("\n===== APPLICATION SETTINGS =====")

print("Theme:", config["settings"]["theme"])
print("Language:", config["settings"]["language"])
print("Notifications:", config["settings"]["notifications"])
print("Maximum Students:", config["settings"]["max_students"])


# Step 6: Modify one setting in memory
config["settings"]["theme"] = "dark"

print("\nTheme changed to:", config["settings"]["theme"])


# Step 7: Write updated configuration back to JSON
with open(filename, "w", encoding="utf-8") as file:

    json.dump(config, file, indent=4)

print("\nUpdated configuration saved successfully!")

