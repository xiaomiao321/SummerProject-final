# Additional clean files
cmake_minimum_required(VERSION 3.16)

if("${CONFIG}" STREQUAL "" OR "${CONFIG}" STREQUAL "Debug")
  file(REMOVE_RECURSE
  "CMakeFiles\\sensor_autogen.dir\\AutogenUsed.txt"
  "CMakeFiles\\sensor_autogen.dir\\ParseCache.txt"
  "sensor_autogen"
  )
endif()
