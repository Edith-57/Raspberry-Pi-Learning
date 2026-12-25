# Obstacle Avoidance Control Logic

The main program repeatedly reads distance and chooses a movement function.

```text
          Read distance
                |
         Is reading valid?
          /          \
        No            Yes
        |              |
      Stop       Is distance < 5 cm?
                    /       \
                  Yes        No
                   |          |
              Turn right  Move forward
```

- Distance below 5 cm: call `robot.Right()`.
- Otherwise: call `robot.Front()`.
- Invalid reading: stop the robot.

The threshold is a demonstration value, not a universal safe distance. A practical robot must account for speed, braking distance, sensor latency and surroundings. This simple logic does not check whether the right-hand path is clear.
