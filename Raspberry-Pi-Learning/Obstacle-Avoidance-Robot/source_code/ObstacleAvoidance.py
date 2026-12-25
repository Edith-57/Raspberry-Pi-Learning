import time
import robot
import ultrasonic

OBSTACLE_DISTANCE = 5.0  # Turn when an obstacle is closer than 5 cm.

try:
    while True:
        distance = ultrasonic.val()

        if distance is None:
            robot.Stop()  # Stop if no valid echo is received.
            print("No echo received; robot stopped.")
        else:
            print(f"Distance: {distance} cm")
            if distance < OBSTACLE_DISTANCE:
                robot.Right()
            else:
                robot.Front()

        time.sleep(0.1)
except KeyboardInterrupt:
    pass
finally:
    robot.cleanup()
