cmake_minimum_required(VERSION 4.4)
project(408_practice C)

set(CMAKE_C_STANDARD 11)

# 目录下每个 .c 文件各自编译成一个可执行文件，
# 这样每个练习都能有自己的 main()，互不冲突。
file(GLOB PRACTICE_SOURCES CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/*.c")

foreach(src ${PRACTICE_SOURCES})
    get_filename_component(target ${src} NAME_WE)
    add_executable(${target} ${src})
endforeach()
