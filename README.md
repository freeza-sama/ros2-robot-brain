# Mini Robot Brain - ROS2

A 4-node ROS2 system simulating autonomous robot navigation using turtlesim.

## Architecture
Sensor → Decision → Motor Controller → Robot
                  → Logger

## Nodes
- `asensturt.py` - Fake LIDAR sensor, publishes random distance values
- `adecision.py` - Decision node, obstacle avoidance logic (FORWARD/SLOW/STOP)
- `amotor.py` - Motor controller, converts commands to velocity
- `alogger.py` - System monitor, logs all data

## How to Run
1. ros2 run turtlesim turtlesim_node
2. ros2 launch my_robot_controller robot_brain.launch.py
