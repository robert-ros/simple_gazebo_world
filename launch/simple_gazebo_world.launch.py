# launch/gz_sim_harmonic_launch.py
from launch import LaunchDescription
from launch.actions import ExecuteProcess
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():

    world_path = os.path.join(
        get_package_share_directory('simple_gazebo_world'),
        'worlds', 'simple_gazebo_world.world'
    )

    return LaunchDescription([

        ExecuteProcess(
            cmd=[
                'gz', 'sim', world_path
            ],
            output='screen'
        )
    ])