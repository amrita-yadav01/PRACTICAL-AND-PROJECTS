import time

text = "Python is amazing!"
print("Type this:", text)

start = time.time()
typed = input("Start typing: ")
end = time.time()

speed = len(text.split()) / (end - start) * 60
print("Your speed:", int(speed), "WPM")