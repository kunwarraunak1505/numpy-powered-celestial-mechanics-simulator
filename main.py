import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Gravitational constant
G = 6.67430e-11  # N m^2/kg^2

# Simulation parameters
dt = 0.01  # Time step (seconds)
simulation_time = 100  # Simulation duration (seconds)

# Celestial body data (mass in kg, initial position in meters, initial velocity in m/s)
bodies = np.array([
    [1.989e30, np.array([0.0, 0.0]), np.array([0.0, 0.0])],  # Sun
    [5.972e24, np.array([1.496e11, 0.0]), np.array([0.0, 29780])],  # Earth
])

# Function to calculate gravitational force
def gravitational_force(m1, m2, r):
    distance = np.linalg.norm(r)
    if distance == 0:
        return np.array([0.0, 0.0])
    force_magnitude = (G * m1 * m2) / (distance**2)
    force_direction = r / distance
    return force_magnitude * force_direction

# Simulation loop
positions = np.zeros((len(bodies), int(simulation_time / dt), 2))
for i in range(len(bodies)):
    positions[i, 0] = bodies[i, 1]

for t in range(int(simulation_time / dt) -1):
    for i in range(len(bodies)):
        net_force = np.array([0.0, 0.0])
        for j in range(len(bodies)):
            if i != j:
                r = bodies[j, 1] - bodies[i, 1]
                net_force += gravitational_force(bodies[i, 0], bodies[j, 0], r)
        acceleration = net_force / bodies[i, 0]
        bodies[i, 2] += acceleration * dt
        bodies[i, 1] += bodies[i, 2] * dt
        positions[i, t+1] = bodies[i, 1]


# Plotting
fig, ax = plt.subplots()
lines = []
for i in range(len(bodies)):
    line, = ax.plot([], [], label=f'Body {i+1}')
    lines.append(line)

ax.set_xlabel('x (m)')
ax.set_ylabel('y (m)')
ax.set_title('Celestial Mechanics Simulation')
ax.legend()
ax.set_aspect('equal')

def animate(i):
    for j in range(len(bodies)):
        lines[j].set_data(positions[j, :i+1, 0], positions[j, :i+1, 1])
    return lines

ani = animation.FuncAnimation(fig, animate, frames=int(simulation_time / dt), interval=10, blit=True)
plt.show()