import time
from datetime import datetime

reminder = input("Enter reminder: ")
minutes = int(input("Remind after (minutes): "))

print(f"⏳ Reminder set for {minutes} minutes...\n")
time.sleep(minutes * 60)
print(f"🔔 Reminder: {reminder}")
