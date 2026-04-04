import math
#User Input
mass =  float(input("Enter initial mass (kg): "))
thrust = float(input("Enter Thrust (N):  "))
burn_rate = float(input("Enter the fuel Burn Rate (Kg/s): "))
velocity = float(input("Enter the Initial Velocity (m/s): "))
angle = float(input("Enter lauch angle (degrees): "))
#Constants
g = 9.81  #Gravity
dt = 0.01 #Time Steps
Cd = 0.1 #Drag Constant
#Initial Values 
theta = math.radians(angle) 
vx = velocity * math.cos(theta)
vy = velocity * math.sin(theta)
x = 0
y = 0
t = 0
max_height = 0
time_of_flight = 0
#Simulation Loop
while y >= 0:
    #Forces Applied By Drag
    drag_x = Cd * vx * abs(vx)
    drag_y = Cd * vy * abs(vy)
#   Weight
    weight = mass * g 
#Forces
    fx = -drag_x
    fy = thrust - weight - drag_y
#    Acceleration
    ax = fx / mass 
    ay = fy / mass
# Updates Velocity 
    vx += ax * dt
    vy += ay * dt
# Updates Positon
    x += vx * dt
    y += vy * dt
# Updates Mass(Fuel Burn)
    if mass > burn_rate * dt:
     mass -= burn_rate * dt
     current_thrust = thrust
    else:
     mass = 0
     current_thrust = 0
     
#  Tracks Maximum Height
    if y > max_height:
        max_height = y
# Updates time
    t += dt

# Final Output Of Simulation

time_of_flight = t
range_distance = x

print("      RESULTS      ")
print(f"Max Height: {max_height:.2f}m")
print(f"Time Of Flight: {time_of_flight:.2f}s")
print (f"Range {range_distance:.2f}m")


    
       







    

