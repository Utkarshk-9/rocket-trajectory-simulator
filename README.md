# rocket-trajectory-simulator
Overview

This project simulates the two-dimensional motion of a rocket using fundamental physics principles. It models thrust, gravity, aerodynamic drag, and changing mass due to fuel consumption. The simulation runs step-by-step over small time intervals to approximate the rocket’s trajectory from launch until it returns to the ground.

The model is based on Newton’s Second Law of Motion and uses numerical integration to update velocity and position over time.

Features
Thrust-based motion during fuel burn
The gravitational force acts throughout the flight
Air resistance (drag) in both horizontal and vertical directions
Decreasing mass due to fuel consumption
Time-stepped simulation using small intervals (dt)
Computes:
Maximum height
Time of flight
Horizontal range
Physics Model

The motion is governed by:

F = ma

Forces considered in the simulation:

Thrust (active only while fuel is available)
Weight (mg, acting downward)
Drag (proportional to velocity and opposing motion)

The simulation uses a numerical update method where acceleration is computed from net force, then used to update velocity and position incrementally over time.

Technologies Used,
Python 3
Standard math library
How to Run
Clone the repository:
git clone https://github.com/your-username/rocket-trajectory-simulator.git
cd rocket-trajectory-simulator
Run the script:
python main.py
Provide inputs when prompted:
Initial mass (kg)
Thrust (N)
Fuel burn rate (kg/s)
Initial velocity (m/s)
Launch angle (degrees)
Example

Input:
Mass: 50
Thrust: 1500
Burn Rate: 0.5
Velocity: 20
Angle: 45

Output:
Max Height: 120.45 m
Time of Flight: 12.30 s
Range: 210.67 m
