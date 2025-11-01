import cv2
import numpy as np
# import Lvideo_die as lib 
cap = cv2.VideoCapture(0)
color = [0,255,0]
cuenta_verde = 0
cuenta_azul = 0
cuenta_rojo = 0


contado_verde = False
contado_azul = False
contado_rojo = False


UMBRAL_CONTEO = 21000

pizarra = np.zeros((150,250,3),dtype=np.uint8)
cv2.line(pizarra,(125,1),(125,149),(0,255,0),5)
cv2.line(pizarra,(110,1),(110,149),(0,255,0),5)
cv2.putText(pizarra,'Cuenta onjetos de colores RGB',(50,130),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,255),2)
cv2.putText(pizarra,'Diego, martin, yohani',(35,25),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,255),2)


cv2.putText(pizarra,'Verdes='+str(cuenta_verde),(10,50),cv2.FONT_HERSHEY_SIMPLEX,0.5,(255,255,255),1)
cv2.putText(pizarra,'Azules='+str(cuenta_azul),(10,75),cv2.FONT_HERSHEY_SIMPLEX,0.5,(255,255,255),1)
cv2.putText(pizarra,'Rojos='+str(cuenta_rojo),(10,100),cv2.FONT_HERSHEY_SIMPLEX,0.5,(255,255,255),1)


while(cap.isOpened()):
    verde_ini = np.array([38,80,50])
    verde_fin = np.array([85,255,255])
    azul_ini = np.array([100,150,0])
    azul_fin = np.array([140,255,255])
    rojo_ini = np.array([0,150,150])
    rojo_fin = np.array([10,255,255])

    ret, frame = cap.read()
    if not ret:
        break 

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    
    mask = cv2.inRange(hsv, verde_ini, verde_fin)
    maskAzul = cv2.inRange(hsv, azul_ini, azul_fin)
    maskrojo = cv2.inRange(hsv, rojo_ini, rojo_fin)

    
    verdele = cv2.countNonZero(mask)
    Azule = cv2.countNonZero(maskAzul)
    rojole = cv2.countNonZero(maskrojo)
    
    
    

    
    if (verdele > UMBRAL_CONTEO) and not contado_verde:
        cuenta_verde += 1
        contado_verde = True 
    elif (verdele <= UMBRAL_CONTEO):
        contado_verde = False 

    
    if (Azule > UMBRAL_CONTEO) and not contado_azul:
        cuenta_azul += 1
        contado_azul = True 
    elif (Azule <= UMBRAL_CONTEO):
        contado_azul = False 

   
    if (rojole > UMBRAL_CONTEO) and not contado_rojo:
        cuenta_rojo += 1
        contado_rojo = True
    elif (rojole <= UMBRAL_CONTEO):
        contado_rojo = False 


    
    cv2.rectangle(pizarra, (5, 40), (200, 110), (0, 0, 0), -1) 

    
    cv2.putText(pizarra,'Verdes='+str(cuenta_verde),(10,50),cv2.FONT_HERSHEY_SIMPLEX,0.5,(255,255,255),1)
    cv2.putText(pizarra,'Azules='+str(cuenta_azul),(10,75),cv2.FONT_HERSHEY_SIMPLEX,0.5,(255,255,255),1)
    cv2.putText(pizarra,'Rojos='+str(cuenta_rojo),(10,100),cv2.FONT_HERSHEY_SIMPLEX,0.5,(255,255,255),1)


    
    roi = mask[1:480,250:450] 

    cv2.imshow('Ventana', mask)
    cv2.imshow('pizarra', pizarra)
    cv2.imshow('Ventana Azul', maskAzul)
    cv2.imshow('rojo',maskrojo)
    cv2.imshow('ROI', roi)


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    elif(cv2.waitKey(1) & 0xFF == ord('r')):
        color=[255,0,0] 

cap.release()
cv2.destroyAllWindows()