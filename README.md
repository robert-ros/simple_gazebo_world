# simple_gazebo_world

This package provides an example of setting up a Gazebo Sim Harmonic world with models contained within the same ROS 2 package.

Clone repository:
```
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
git clone https://github.com/robert-ros/simple_gazebo_world.git
```

Build:

```
cd ~/ros2_ws
colcon build --symlink-install
source  install/setup.bash
```

Once the workspace is sourced the `GZ_SIM_RESOURCE_PATH` is set automatically. See `env-hooks` folder and `CMakeLists.txt` file. Make sure that the following command returns the path to the models:

```
echo $GZ_SIM_RESOURCE_PATH
```

Run world:

```
ros2 launch simple_gazebo_world simple_gazebo_world.launch.py
```