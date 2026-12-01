cmake_minimum_required(VERSION 3.16)
project(SandboxBoundaryTester LANGUAGES CXX)

include(CTest)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

if(CMAKE_CXX_COMPILER_ID MATCHES "^(GNU|Clang|AppleClang)$")
    add_compile_options(-Wall -Wextra -Wpedantic)
endif()

add_executable(sbt sbt.cpp)
add_executable(probe_confidentiality probe_confidentiality.cpp)
add_executable(probe_integrity probe_integrity.cpp)

if(BUILD_TESTING)
    find_package(Python3 REQUIRED COMPONENTS Interpreter)

    add_test(
        NAME confidentiality_shared
        COMMAND "${Python3_EXECUTABLE}"
                "${CMAKE_CURRENT_SOURCE_DIR}/tests/confidentiality_shared.py"
                "$<TARGET_FILE:sbt>"
                "$<TARGET_FILE:probe_confidentiality>"
    )
endif()
