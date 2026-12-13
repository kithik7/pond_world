import py5 

def setup():
    py5.size(600,400) #600 pixels wide, 400 tall

def draw(): 
    py5.background(20, 60, 90) #paints whole window dark blue (each val -= amount of rgb, like mixing color)
    py5.circle(py5.mouse_x, py5.mouse_y, 20) #draws a circle of size 20, wherever my mouse is

py5.run_sketch()