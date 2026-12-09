cmake_minimum_required(VERSION 3.20)
project(GobangAI_Qt)

set(CMAKE_CXX_STANDARD 17)

set(CMAKE_AUTOMOC ON)
set(CMAKE_AUTORCC ON)
set(CMAKE_AUTOUIC ON)

set(CMAKE_PREFIX_PATH "D:/Qt/5.15.2/mingw81_64")

find_package(Qt5 REQUIRED COMPONENTS Widgets)

add_executable(GobangAI_Qt
        main.cpp
        GobangWindow.h
        GobangWindow.cpp) 

target_link_libraries(GobangAI_Qt Qt5::Widgets)