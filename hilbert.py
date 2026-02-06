import numpy as np
import ctypes
import pygame as pg

def make_surface_rgba(array):
    """Returns a surface made from a [w, h, 4] numpy array with per-pixel alpha
    """
    shape = array.shape
    if len(shape) != 3 and shape[2] != 4:
        raise ValueError("Array not RGBA")

    # Create a surface the same width and height as array and with
    # per-pixel alpha.
    surface = pg.Surface(shape[0:2], pg.SRCALPHA, 32)

    # Copy the rgb part of array to the new surface.
    pg.pixelcopy.array_to_surface(surface, array[:,:,0:3])

    # Copy the alpha part of array to the surface using a pixels-alpha
    # view of the surface.
    surface_alpha = np.array(surface.get_view('A'), copy=False)
    surface_alpha[:,:] = array[:,:,3]

    return surface

def iterate(M):
    n = (M.shape[0]).bit_length()
    Mout = np.zeros((2**(n+1)-1,2**(n+1)-1),dtype=bool)
    Mout[2**n-1,2**n-1] = 1
    for i in range(2**n-1):
        Mout[2**n-1,i] = 1
        Mout[2**n-1,2**n+i] = 1
        Mout[2**n+i,2**n-1] = 1
        for j in range(2**n-1):
            Mout[i,j] = M[i,j]
            Mout[i,2**n+j] = M[i,j]
            Mout[2**n+j,2**n-2-i] = not M[i,j]
            Mout[2**n+2**n-2-j,2**n+i] = not M[i,j]
    return Mout

def hilbert(n):
    out = np.array([[1]],dtype=bool)
    for i in range(n):
        out = iterate(out)
    return out


border = 10

scale = 5
n = 6
M = hilbert(n)


ctypes.windll.user32.SetProcessDPIAware()

pg.init()

shape = (scale*(2**(n+1)-1)+2*border,scale*(2**(n+1)-1)+2*border)
screen = pg.display.set_mode(shape)
screen.fill([255,255,255])
S = pg.pixelarray.PixelArray(screen)
for i in range(scale*(2**(n+1)-1)):
    for j in range(scale*(2**(n+1)-1)):
        S[j+border,i+border] = 0 if M[i//scale,j//scale] else 2**24-1
for i in range(border):
    for j in range(scale*(2**(n+1)-1)+2*border):
        x = max(border-j,0,j-(scale*(2**(n+1)-1)+border-1))
        k = int(255*(np.atan(x/(i+1))/(np.pi/2)))
        S[j,scale*(2**(n+1)-1)+border+i] = (256**2+256+1)*k

#pg.draw.rect(screen,[0,0,0],(border,scale*(2**(n+1)-1)+border,scale*(2**(n+1)-1),border))
pg.display.update()
#I = make_surface_rgba(


