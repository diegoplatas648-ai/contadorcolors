import numpy as np
import cv2
import color

def cambiar_blanco_a_azul(frame_bin):
    frame_color = cv2.cvtColor(frame_bin, cv2.COLOR_GRAY2BGR)
    alto, ancho, _ = frame_color.shape

    for y in range(alto):
        for x in range(ancho):
            if np.array_equal(frame_color[y, x], [255, 255, 255]):
                
                frame_color[y, x] = [255, 0, 0]
    return frame_color





cap = cv2.VideoCapture(0)
while(cap.isOpened()):
    ret, frame = cap.read()
    frame_gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    ret,frame_bin = cv2.threshold(frame_gris, 127,255, cv2.THRESH_BINARY)
    frame_bin_azul = cambiar_blanco_a_azul(frame_bin)
    
    cv2.imshow('Ventana2', frame_bin)
    cv2.imshow('Ventana3', frame_bin_azul)
    
    if (cv2.waitKey(1) & 0xFF == ord('q')):#si la tecla presionada es q salir
    	break
cap.release()
cv2.destroyAllWindows()