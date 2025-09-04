cmake_minimum_required(VERSION 3.7)
project(simple_gazebo_world)

# Dependencias
find_package(gazebo QUIET)
find_package(ament_cmake REQUIRED)

# Instalar carpetas de recursos
install(
  DIRECTORY
    models
    launch
    worlds
  DESTINATION share/${PROJECT_NAME}/
)

# Registrar hooks de entorno
ament_environment_hooks("${CMAKE_CURRENT_SOURCE_DIR}/env-hooks/simple_gazebo_world.dsv.in")
ament_environment_hooks("${CMAKE_CURRENT_SOURCE_DIR}/env-hooks/simple_gazebo_world.sh.in")

# Declarar paquete ament
ament_package()