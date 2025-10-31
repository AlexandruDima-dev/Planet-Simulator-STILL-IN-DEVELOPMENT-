#IMPORTS
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D


#=======================================================================
#NOTES
#=======================================================================



# # Create 3D figure
# fig = plt.figure(figsize=(7,7), facecolor='black') # Sets the size of the figure, and also the backround colour
# ax = fig.add_subplot(111, projection='3d', facecolor='black') # makes the Graph 3D

# ax.set_xlim(-6,6)#Sets The View Points so that it can only be viewed from left to right
# ax.set_ylim(-6,6)#sets the viewpoints from up and down
# ax.set_zlim(-6,6)#also for the backwards and forwards

# ax.axis('off')  # hide axes

# # Planet initial position
# x1 = [5]
# y1 = [0]
# z1 = [0]

# # Planet as Line3D object
# planet, = ax.plot([1], [0], [0], 'o', color='blue', markersize=18)
# #The Sun
# ax.scatter(0,0,0, color ='yellow', edgecolors='white', alpha=0.8, s=1000)
# # Trail line (optional)
# trail, = ax.plot([5], [0], [0], color='blue', linewidth=1)

# def animation(frame):
#     angle = np.radians(frame)
#     x = 5 * np.cos(angle)
#     y = 5 * np.sin(angle)
#     z = 0  # keep planet in xy-plane for simplicity

#     # Update trail
#     x1.append(x)
#     y1.append(y)
#     z1.append(z)
#     trail.set_data([x1, y1])           # update xy
#     trail.set_3d_properties(z1)        # update z

#     # Move planet
#     planet.set_data([x], [y])
#     planet.set_3d_properties([z])

#     return planet, trail

# ani = FuncAnimation(fig, animation, frames=360, interval=30, blit=False)
# plt.show()


#============================================================================
#Main Graphics
#============================================================================

#Fig Atrubitues 67

fig = plt.figure(figsize=(7,7), facecolor='Black')
ax = fig.add_subplot(111, projection = '3d', facecolor ='Black')
ax.set_xlim(-6,6)
ax.set_ylim(-6,6)
ax.set_zlim(-6,6)
ax.axis('off')

def mercury():
    #Mercury
    x_mercury =[2]
    y_mercury =[0]
    z_mercury =[0]
    mercury, = ax.plot([2],[0],[0], marker='o', color='#504E51', markersize=5.5)
    trail_mercury, = ax.plot([2], [0], [0], color='#504E51', linewidth=1)
    
    def mercury_animation(frame):
        angle = np.radians(frame)
        x = 2 * np.cos(angle)
        y = 2 * np.sin(angle)
        z = 0  
        
        # Update trail
        x_mercury.append(x)
        y_mercury.append(y)
        z_mercury.append(z)
        trail_mercury.set_data(x_mercury, y_mercury)          
        trail_mercury.set_3d_properties(z_mercury)      
        
        
        mercury.set_data([x], [y])
        mercury.set_3d_properties([z])
    
    ani_mercury = FuncAnimation(fig, mercury_animation, frames=360, interval=30, blit=False)
    return ani_mercury
    

def Venus():
    #VENUS
    
    x_venus =[3]
    y_venus = [0]
    z_venus  =[0]
    
    venus, =ax.plot([2],[0],[0], marker ='o', color ="#AA7D00", markersize =8.5)
    venus_trail, = ax.plot([3],[0],[0],color ="#AA7D00", linewidth =1 )
    
    def venus_animation(frame):
        angle = np.radians(frame)
        x = 3 * np.cos(angle)
        y = 3 * np.sin(angle)
        z = 0
        
        x_venus.append(x)
        y_venus.append(y)
        z_venus.append(z)
        venus_trail.set_data(x_venus, y_venus)
        venus_trail.set_3d_properties(z_venus)

        venus.set_data([x], [y])
        venus.set_3d_properties([z])
    ani_venus = FuncAnimation(fig, venus_animation, frames=360, interval = 30, blit = False)
    return ani_venus


import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def solar_system():

    # Fig Attributes
    fig = plt.figure(figsize=(7,7), facecolor='Black')
    ax = fig.add_subplot(111, projection='3d', facecolor='Black')
    ax.set_xlim(-10,10)
    ax.set_ylim(-10,10)
    ax.set_zlim(-10,10)
    ax.axis('off')

    # Base speed: Mercury
    mercury_speed = 4          # degrees per frame

    # Other planets relative to Mercury
    venus_speed   = mercury_speed * 88 / 225
    earth_speed   = mercury_speed * 88 / 365
    mars_speed    = mercury_speed * 88 / 687
    jupiter_speed = mercury_speed * 88 / 4333
    saturn_speed  = mercury_speed * 88 / 10759
    uranus_speed  = mercury_speed * 88 / 30687
    neptune_speed = mercury_speed * 88 / 60190 

    # Mercury
    x_mercury =[2]
    y_mercury =[0]
    z_mercury =[0]
    mercury, = ax.plot([2],[0],[0], marker='o', color='#504E51', markersize=5.5)
    trail_mercury, = ax.plot([2], [0], [0], color='#504E51', linewidth=1)
    
    def mercury_animation(frame):
        angle = np.radians((frame * mercury_speed) % 360)
        x = 2 * np.cos(angle)
        y = 2 * np.sin(angle)
        z = 0
        x_mercury.append(x)
        y_mercury.append(y)
        z_mercury.append(z)
        trail_mercury.set_data(x_mercury, y_mercury)          
        trail_mercury.set_3d_properties(z_mercury)      
        mercury.set_data([x], [y])
        mercury.set_3d_properties([z])
    
    ani_mercury = FuncAnimation(fig, mercury_animation, frames=100000, interval=30, blit=False)
    
    # Venus
    x_venus =[3]
    y_venus = [0]
    z_venus  =[0]
    venus, = ax.plot([3],[0],[0], marker ='o', color ="#AA7D00", markersize =8.5)
    venus_trail, = ax.plot([3],[0],[0],color ="#AA7D00", linewidth =1 )
    
    def venus_animation(frame):
        angle = np.radians((frame * venus_speed) % 360)
        x = 3 * np.cos(angle)
        y = 3 * np.sin(angle)
        z = 0
        x_venus.append(x)
        y_venus.append(y)
        z_venus.append(z)
        venus_trail.set_data(x_venus, y_venus)
        venus_trail.set_3d_properties(z_venus)
        venus.set_data([x], [y])
        venus.set_3d_properties([z])
        
    ani_venus = FuncAnimation(fig, venus_animation, frames=100000, interval = 30, blit = False)

    # Earth
    x_earth =[4]
    y_earth =[0]
    z_earth =[0]
    earth, = ax.plot([4],[0],[0], marker ='o', color ="#003CAA", markersize = 10 )    
    earth_trail,= ax.plot([4], [0], [0], color = '#003CAA', linewidth=1)

    def earth_animation(frame):
        angle = np.radians((frame * earth_speed) % 360)
        x = 4 * np.cos(angle)
        y = 4 * np.sin(angle)
        z = 0
        x_earth.append(x)
        y_earth.append(y)
        z_earth.append(z)
        earth_trail.set_data(x_earth, y_earth)
        earth_trail.set_3d_properties(z_earth)
        earth.set_data([x], [y])
        earth.set_3d_properties([z])

    ani_earth = FuncAnimation(fig, earth_animation, frames=100000, interval = 30, blit =False )

    # Mars
    x_mars = [5]
    y_mars = [0]
    z_mars = [0]
    mars, = ax.plot([5],[0],[0], marker='o', color ="#B83B09", markersize=6)
    mars_trail, = ax.plot([5],[0],[0], color ="#B83B09", linewidth=1)

    def mars_animation(frame):
        angle = np.radians((frame * mars_speed) % 360)
        x = 5 * np.cos(angle)
        y = 5 * np.sin(angle)
        z = 0
        x_mars.append(x)
        y_mars.append(y)
        z_mars.append(z)
        mars_trail.set_data(x_mars, y_mars)
        mars_trail.set_3d_properties(z_mars)
        mars.set_data([x], [y])
        mars.set_3d_properties([z])

    ani_mars = FuncAnimation(fig, mars_animation, frames=100000, interval=30, blit=False)

    # Jupiter
    x_jupiter = [6]
    y_jupiter = [0]
    z_jupiter = [0]
    jupiter, = ax.plot([6],[0],[0], marker='o', color ="#C88B3A", markersize=14)
    jupiter_trail, = ax.plot([6],[0],[0], color ="#C88B3A", linewidth=1)

    def jupiter_animation(frame):
        angle = np.radians((frame * jupiter_speed) % 360)
        x = 6 * np.cos(angle)
        y = 6 * np.sin(angle)
        z = 0
        x_jupiter.append(x)
        y_jupiter.append(y)
        z_jupiter.append(z)
        jupiter_trail.set_data(x_jupiter, y_jupiter)
        jupiter_trail.set_3d_properties(z_jupiter)
        jupiter.set_data([x], [y])
        jupiter.set_3d_properties([z])

    ani_jupiter = FuncAnimation(fig, jupiter_animation, frames=100000, interval=30, blit=False)

    # Saturn
    x_saturn = [7]
    y_saturn = [0]
    z_saturn = [0]
    saturn, = ax.plot([7],[0],[0], marker='o', color ="#DDB56F", markersize=12)
    saturn_trail, = ax.plot([7],[0],[0], color ="#DDB56F", linewidth=1)

    def saturn_animation(frame):
        angle = np.radians((frame * saturn_speed) % 360)
        x = 7 * np.cos(angle)
        y = 7 * np.sin(angle)
        z = 0
        x_saturn.append(x)
        y_saturn.append(y)
        z_saturn.append(z)
        saturn_trail.set_data(x_saturn, y_saturn)
        saturn_trail.set_3d_properties(z_saturn)
        saturn.set_data([x], [y])
        saturn.set_3d_properties([z])

    ani_saturn = FuncAnimation(fig, saturn_animation, frames=100000, interval=30, blit=False)

    # Uranus
    x_uranus = [8]
    y_uranus = [0]
    z_uranus = [0]
    uranus, = ax.plot([8],[0],[0], marker='o', color ="#6ECEDA", markersize=10)
    uranus_trail, = ax.plot([8],[0],[0], color ="#6ECEDA", linewidth=1)

    def uranus_animation(frame):
        angle = np.radians((frame * uranus_speed) % 360)
        x = 8 * np.cos(angle)
        y = 8 * np.sin(angle)
        z = 0
        x_uranus.append(x)
        y_uranus.append(y)
        z_uranus.append(z)
        uranus_trail.set_data(x_uranus, y_uranus)
        uranus_trail.set_3d_properties(z_uranus)
        uranus.set_data([x], [y])
        uranus.set_3d_properties([z])

    ani_uranus = FuncAnimation(fig, uranus_animation, frames=100000, interval=30, blit=False)

    # Neptune
    x_neptune = [9]
    y_neptune = [0]
    z_neptune = [0]
    neptune, = ax.plot([9],[0],[0], marker='o', color ="#305EEB", markersize=9)
    neptune_trail, = ax.plot([9],[0],[0], color ="#305EEB", linewidth=1)

    def neptune_animation(frame):
        angle = np.radians((frame * neptune_speed) % 360)
        x = 9 * np.cos(angle)
        y = 9 * np.sin(angle)
        z = 0
        x_neptune.append(x)
        y_neptune.append(y)
        z_neptune.append(z)
        neptune_trail.set_data(x_neptune, y_neptune)
        neptune_trail.set_3d_properties(z_neptune)
        neptune.set_data([x], [y])
        neptune.set_3d_properties([z])

    ani_neptune = FuncAnimation(fig, neptune_animation, frames=100000, interval=30, blit=False)

    # Sun
    ax.scatter(0,0,0, color='yellow', edgecolors='white', s=1000, alpha=0.8)
    plt.show()

    return ani_venus, ani_mercury, ani_earth, ani_mars, ani_jupiter, ani_saturn, ani_uranus, ani_neptune


def solar_system_no_trail():

    # Figure setup
    fig = plt.figure(figsize=(7,7), facecolor='black')
    ax = fig.add_subplot(111, projection='3d', facecolor='black')
    ax.set_xlim(-10,10)
    ax.set_ylim(-10,10)
    ax.set_zlim(-10,10)
    ax.axis('off')

    # Base speed (Mercury)
    mercury_speed = 4

    # Relative speeds
    venus_speed   = mercury_speed * 88 / 225
    earth_speed   = mercury_speed * 88 / 365
    mars_speed    = mercury_speed * 88 / 687
    jupiter_speed = mercury_speed * 88 / 4333
    saturn_speed  = mercury_speed * 88 / 10759
    uranus_speed  = mercury_speed * 88 / 30687
    neptune_speed = mercury_speed * 88 / 60190

    # Mercury
    mercury, = ax.plot([2],[0],[0], marker='o', color='#504E51', markersize=5.5)
    def mercury_animation(frame):
        angle = np.radians((frame * mercury_speed) % 360)
        x = 2 * np.cos(angle)
        y = 2 * np.sin(angle)
        mercury.set_data([x],[y])
        mercury.set_3d_properties([0])
    ani_mercury = FuncAnimation(fig, mercury_animation, frames=100000, interval=30, blit=False)

    # Venus
    venus, = ax.plot([3],[0],[0], marker='o', color='#AA7D00', markersize=8.5)
    def venus_animation(frame):
        angle = np.radians((frame * venus_speed) % 360)
        x = 3 * np.cos(angle)
        y = 3 * np.sin(angle)
        venus.set_data([x],[y])
        venus.set_3d_properties([0])
    ani_venus = FuncAnimation(fig, venus_animation, frames=100000, interval=30, blit=False)

    # Earth
    earth, = ax.plot([4],[0],[0], marker='o', color='#003CAA', markersize=10)
    def earth_animation(frame):
        angle = np.radians((frame * earth_speed) % 360)
        x = 4 * np.cos(angle)
        y = 4 * np.sin(angle)
        earth.set_data([x],[y])
        earth.set_3d_properties([0])
    ani_earth = FuncAnimation(fig, earth_animation, frames=100000, interval=30, blit=False)

    # Mars
    mars, = ax.plot([5],[0],[0], marker='o', color='#B83B09', markersize=6)
    def mars_animation(frame):
        angle = np.radians((frame * mars_speed) % 360)
        x = 5 * np.cos(angle)
        y = 5 * np.sin(angle)
        mars.set_data([x],[y])
        mars.set_3d_properties([0])
    ani_mars = FuncAnimation(fig, mars_animation, frames=100000, interval=30, blit=False)

    # Jupiter
    jupiter, = ax.plot([6],[0],[0], marker='o', color='#C88B3A', markersize=14)
    def jupiter_animation(frame):
        angle = np.radians((frame * jupiter_speed) % 360)
        x = 6 * np.cos(angle)
        y = 6 * np.sin(angle)
        jupiter.set_data([x],[y])
        jupiter.set_3d_properties([0])
    ani_jupiter = FuncAnimation(fig, jupiter_animation, frames=100000, interval=30, blit=False)

    # Saturn
    saturn, = ax.plot([7],[0],[0], marker='o', color='#DDB56F', markersize=12)
    def saturn_animation(frame):
        angle = np.radians((frame * saturn_speed) % 360)
        x = 7 * np.cos(angle)
        y = 7 * np.sin(angle)
        saturn.set_data([x],[y])
        saturn.set_3d_properties([0])
    ani_saturn = FuncAnimation(fig, saturn_animation, frames=100000, interval=30, blit=False)

    # Uranus
    uranus, = ax.plot([8],[0],[0], marker='o', color='#6ECEDA', markersize=10)
    def uranus_animation(frame):
        angle = np.radians((frame * uranus_speed) % 360)
        x = 8 * np.cos(angle)
        y = 8 * np.sin(angle)
        uranus.set_data([x],[y])
        uranus.set_3d_properties([0])
    ani_uranus = FuncAnimation(fig, uranus_animation, frames=100000, interval=30, blit=False)

    # Neptune
    neptune, = ax.plot([9],[0],[0], marker='o', color='#305EEB', markersize=9)
    def neptune_animation(frame):
        angle = np.radians((frame * neptune_speed) % 360)
        x = 9 * np.cos(angle)
        y = 9 * np.sin(angle)
        neptune.set_data([x],[y])
        neptune.set_3d_properties([0])
    ani_neptune = FuncAnimation(fig, neptune_animation, frames=100000, interval=30, blit=False)

    # Sun
    ax.scatter(0,0,0, color='yellow', edgecolors='white', s=1000, alpha=0.8)

    plt.show()

    return ani_mercury, ani_venus, ani_earth, ani_mars, ani_jupiter, ani_saturn, ani_uranus, ani_neptune

solar_system_no_trail()






