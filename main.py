import cv2
import numpy as np
import math
import sys
import Menu


def k(s, a):
    if (abs(s) >= 0) & (abs(s) <= 1):
        return (a+2)*(abs(s)**3)-(a+3)*(abs(s)**2)+1
      
    elif (abs(s) > 1) & (abs(s) <= 2):
        return a*(abs(s)**3)-(5*a)*(abs(s)**2)+(8*a)*abs(s)-4*a
    return 0


def padding(img, H, W, C):
    zimg = np.zeros((H+4, W+4, C))
    zimg[2:H+2, 2:W+2, :C] = img

    zimg[2:H+2, 0:2, :C] = img[:, 0:1, :C]
    zimg[H+2:H+4, 2:W+2, :] = img[H-1:H, :, :]
    zimg[2:H+2, W+2:W+4, :] = img[:, W-1:W, :]
    zimg[0:2, 2:W+2, :C] = img[0:1, :, :C]
    
    zimg[0:2, 0:2, :C] = img[0, 0, :C]
    zimg[H+2:H+4, 0:2, :C] = img[H-1, 0, :C]
    zimg[H+2:H+4, W+2:W+4, :C] = img[H-1, W-1, :C]
    zimg[0:2, W+2:W+4, :C] = img[0, W-1, :C]
    return zimg


def bicubic(img, ratio, a):

    H, W, C = img.shape

    img = padding(img, H, W, C)

    dH = math.floor(H*ratio)
    dW = math.floor(W*ratio)

    dstBCBC = np.zeros((dH, dW, 3))

    h = 1/ratio

    print('interpolazione bicubica avviata')
    print('attendi...')

    inc = 0

    for c in range(C):
        for j in range(dH):
            for i in range(dW):
                x, y = i * h + 2, j * h + 2

                x1 = 1 + x - math.floor(x)
                x2 = x - math.floor(x)
                x3 = math.floor(x) + 1 - x
                x4 = math.floor(x) + 2 - x

                y1 = 1 + y - math.floor(y)
                y2 = y - math.floor(y)
                y3 = math.floor(y) + 1 - y
                y4 = math.floor(y) + 2 - y

                mat_l = np.matrix([[k(x1, a), k(x2, a), k(x3, a), k(x4, a)]])
                mat_m = np.matrix([[img[int(y-y1), int(x-x1), c],
                                    img[int(y-y2), int(x-x1), c],
                                    img[int(y+y3), int(x-x1), c],
                                    img[int(y+y4), int(x-x1), c]],
                                   [img[int(y-y1), int(x-x2), c],
                                    img[int(y-y2), int(x-x2), c],
                                    img[int(y+y3), int(x-x2), c],
                                    img[int(y+y4), int(x-x2), c]],
                                   [img[int(y-y1), int(x+x3), c],
                                    img[int(y-y2), int(x+x3), c],
                                    img[int(y+y3), int(x+x3), c],
                                    img[int(y+y4), int(x+x3), c]],
                                   [img[int(y-y1), int(x+x4), c],
                                    img[int(y-y2), int(x+x4), c],
                                    img[int(y+y3), int(x+x4), c],
                                    img[int(y+y4), int(x+x4), c]]])
                mat_r = np.matrix(
                    [[k(y1, a)], [k(y2, a)], [k(y3, a)], [k(y4, a)]])

                dstBCBC[j, i, c] = np.dot(np.dot(mat_l, mat_m), mat_r).item()

    sys.stderr.write('\n')
    sys.stderr.flush()
    dstBCBC = np.clip(dstBCBC, 0, 255).astype(np.uint8)
    return dstBCBC



def NN(img, ratio):
    H, W, C = img.shape
    dH, dW = math.floor(H * ratio), math.floor(W * ratio)
    dstNN = np.zeros((dH, dW, C), dtype=np.uint8)
    h = 1/ratio
    print('interpolazione nearest-neighbor avviata...')
    
    for j in range(dH):
        for i in range(dW):
            SrX = int(round(i * h))
            SrY = int(round(j * h))
            SrX = min(SrX, W - 1)
            SrY = min(SrY, H - 1)
            dstNN[j, i] = img[SrY, SrX]
    return dstNN


Strumenti, iter = (-1,"str"), 0
while Strumenti[0] == -1:
    if iter != 0: 
        retry = input("Selezione Fallita, ritentare? (Y/N)")
        if retry != 'Y':
            print("programma terminato")
            sys.exit()
            break
        Strumenti = Menu.FilePicker()
    else: 
        Menu.Graphics()
        Strumenti = Menu.FilePicker()
    iter += 1


img = cv2.imread(Strumenti[1])
ratio = 2
a = -1/2


dstBCBC = bicubic(img, ratio, a)  
pathBCBC = Menu.Save()
cv2.imwrite(pathBCBC, dstBCBC) 


dstNN = NN(img, ratio)
pathNN = Menu.Save()
cv2.imwrite(pathNN, dstNN)


bicubicImg=cv2.imread(pathBCBC)
NNImg = cv2.imread(pathNN)

print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
print('Dimensioni Immagine Originale:',img.shape)
print('Dimensioni Immagine Scalata (BCBC):',bicubicImg.shape)
print('Dimensioni Immagine Scalata (NN):',NNImg.shape)


