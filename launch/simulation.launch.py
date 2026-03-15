import os
from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import xacro

def generate_launch_description():
    drone_pkg = get_package_share_directory('drone_racing')
    urdf_file = os.path.join(drone_pkg, 'urdf', 'drone.urdf.xacro')
    robot_desc = xacro.process_file(urdf_file).toxml()

    return LaunchDescription([
        ExecuteProcess(
            cmd=[
                'gazebo', '--verbose',
                '-s', 'libgazebo_ros_init.so',
                '-s', 'libgazebo_ros_factory.so'
            ],
            additional_env={'GAZEBO_MODEL_PATH':
                os.path.expanduser('~/ros2_ws/src/ROS_Hackathon_Xpecto26_World/models')},
            output='screen'
        ),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_desc}],
            output='screen'
        ),
        TimerAction(period=8.0, actions=[
            Node(
                package='gazebo_ros',
                executable='spawn_entity.py',
                arguments=[
                    '-entity', 'quadrotor',
                    '-topic', 'robot_description',
                    '-x', '0', '-y', '0', '-z', '0.5'
                ],
                output='screen'
            ),
        ])
    ])
