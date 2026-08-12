import time

def traffic_light():
    while True:
        print("\nLight: RED - Stop")
        print("Pedestrian Signal: Walk")
        time.sleep(3)

        print("\nLight: GREEN - Go")
        print("Pedestrian Signal: Don't Walk")
        time.sleep(4)

        print("\nLight: YELLOW - Slow Down")
        print("Pedestrian Signal: Wait")
        time.sleep(2)

# traffic_light()  # Uncomment to run