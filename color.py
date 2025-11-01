import numpy as np
import cv2

def cambiar_blanco_a_azul(frame_bin):
    
    frame_color = cv2.cvtColor(frame_bin, cv2.COLOR_GRAY2BGR)
    alto, ancho, _ = frame_color.shape

   
    for y in range(alto):
        for x in range(ancho):
            
            if np.array_equal(frame_color[y, x], [255, 255, 255]):
                
                frame_color[y, x] = [255, 0, 0]
    return frame_color