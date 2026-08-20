def thermostat_action(current_temperature):
    """Determine the action based on the current temperature."""
    if current_temperature < 18:
        return "Turn On Heater"
    elif current_temperature > 25:
        return "Turn on AC"
    return "No Action to be Taken"


current_temp = int(input("Enter the Room Temperature: "))
action = thermostat_action(current_temp)
print(f"Action: {action}")
