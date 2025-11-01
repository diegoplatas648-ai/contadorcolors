import matplotlib.pyplot as plt
import cv2
import Lvideo_die
image = cv2.imread("gris.jpg")
frame_gris = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
ret,frame_bin = cv2.threshold(frame_gris,127,255,cv2.THRESH_BINARY)
acolor = Lvideo_die.cambiar_color_normal([0,165,165],frame_bin)
plt.imshow(acolor)
plt.show(block=False)
plt.waitforbuttonpress()
plt.close()

