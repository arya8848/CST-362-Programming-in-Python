#7. Convert the seconds to hours : minute : seconds
sec = int(input("Enter seconds: "))

hours = sec // 3600
minutes = (sec % 3600) // 60
seconds = sec % 60

print(hours, ":", minutes, ":", seconds)