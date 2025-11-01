import cv2
import numpy as np
import Lvideo_die
cap = cv2.VideoCapture(0)
color=[0,255,0]
while(cap.isOpened()):
    ret, frame = cap.read()
    
    print(frame.shape)
    frame_gris = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    ret,frame_bin = cv2.threshold(frame_gris,127,255,cv2.THRESH_BINARY)
    ret,framedemicolor = cv2.threshold(frame_gris,127,255,cv2.THRESH_BINARY)
    ret,frame_bin_inv = cv2.threshold(frame_gris,127,255,cv2.THRESH_BINARY_INV)
    contours, hierarchy = cv2.findContours(frame_bin, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    acolor=Lvideo_die.cambiar_color_numpy(color,frame_bin_inv)

    cv2.imshow('ventana', acolor)
    cv2.imshow('ventana2', frame_bin_inv)
    
    
   
    if (cv2.waitKey(1) & 0xFF == ord('q')):#si la tecla presionada es q salir
        break
    elif (cv2.waitKey(1) & 0xFF == ord('r')):
        color=[0,0,255]
    elif (cv2.waitKey(1) & 0xFF == ord('g')):
        color=[0,255,0]
    elif (cv2.waitKey(1) & 0xFF == ord('b')):
        color=[255,0,0]
    
cap.release()
cv2.destroyAllWindows()

