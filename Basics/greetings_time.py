import time
timestamp = int(time.strftime('%H'))
print(timestamp)
if (12 >timestamp >= 5):
   print("Good morning")
elif(18 >= timestamp >= 12):
   print("Good afternoon")
elif(21 > timestamp >18):
    print("good evening")
else:
     print("Good Night")