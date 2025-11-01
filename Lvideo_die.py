import numpy as np
def cambiar_color_normal(color,img_bin):
    filas=img_bin.shape[0]
    cols=img_bin.shape[1]
    img_color=np.zeros((filas,cols,3),dtype=np.uint8)
    for i in range(0,filas,1):
        for j in range (0,cols,1):
            if(img_bin[i][j]==255):
                img_color[i][j]=color
    return img_color
def cambiar_color_numpy(color,mascara):
    filas=mascara.shape[0]
    cols=mascara.shape[1]
    brg = np.zeros((filas,cols,3), dtype=np.uint8)
    brg[mascara == 255] = color
    return brg