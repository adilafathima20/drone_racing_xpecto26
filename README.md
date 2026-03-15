# Autonomous Drone Gate Racing — Xpecto 2026

## Overview
ROS2-based autonomous drone system for navigating through aerial gates
in a Gazebo simulated environment.

## Drone Specifications
| Parameter | Value |
|-----------|-------|
| Total mass | 1.5 kg |
| Body size | 0.30 x 0.30 x 0.08 m |
| Motor span | 0.60 m |
| Thrust coefficient | 8.54858e-06 |
| Max motor RPM | ~8000 RPM |

## Sensors
| Sensor | Topic | Rate |
|--------|-------|------|
| RGB Camera | /camera/image_raw | 30 Hz |
| Depth Camera | /depth_camera/depth/image_raw | 15 Hz |
| IMU | /imu/data | 200 Hz |
| LiDAR | /lidar/scan | 10 Hz |

## Nodes
- gate_detector.py — detects gates using OpenCV
- pid_controller.py — 6DOF PID flight control
- mission_manager.py — sequential gate state machine

## Build and Run
```bash
source /opt/ros/humble/setup.bash
cd ~/ros2_ws
colcon build
source install/setup.bash
gazebo --verbose -s libgazebo_ros_init.so -s libgazebo_ros_factory.so
```
