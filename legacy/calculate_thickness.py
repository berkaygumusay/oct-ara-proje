"""Original interactive thickness prototype. Its local example call was removed."""

import cv2
import glob
import os
import time
import numpy as np
import math

def getPath(folder_path):
    jpg_files = glob.glob(os.path.join(folder_path, '*.png'))
    jpg_file_names = [os.path.basename(file) for file in jpg_files]

    return jpg_file_names


def getBorders(img,index):
    thickness = [[img.shape[0]-1 for _ in range(img.shape[1])] for _ in range(3)]
    cnt=0
    for i in thickness[1]:
        thickness[1][cnt]=0
        cnt=cnt+1
    counterI=0
    counterI=0
    for i in img:
        counterJ=0
        for j in i:
            if(j[index] == 255):
                if(counterI>thickness[1][counterJ]):
                    if(counterI<thickness[0][counterJ]):
                        thickness[0][counterJ]=counterI
                    else:
                        thickness[1][counterJ]=counterI
                    thickness[2][counterJ]=int((thickness[0][counterJ]+thickness[1][counterJ])/2)
            counterJ = counterJ + 1
        counterI=counterI + 1
    return thickness

def clcThicknessInterval(img,thickness,poli,maxThick,start,size):
    mean=0
    meanCounter=0
    #start=int(img.shape[1]/3)
    end=start+size
    for i in range (1,len(thickness[0])):
        if(i>=start and i<=end):
            cv2.line(img, (i,thickness[0][i]), (i-1,thickness[0][i-1]), (0,0,255), 2)
            cv2.line(img, (i,thickness[1][i]), (i-1,thickness[1][i-1]), (0,0,255), 2)
            if(thickness[1][i]-thickness[0][i]>maxThick[0]):
                maxThick[0]=thickness[1][i]-thickness[0][i]
                maxThick[1]=i
            img[int(poli[0]),int(poli[1])]=[0,255,255]
            mean=thickness[1][i]-thickness[0][i]+mean
            meanCounter=meanCounter+1
        else:
            cv2.line(img, (i,thickness[0][i]), (i-1,thickness[0][i-1]), (0,255,0), 2)
            cv2.line(img, (i,thickness[1][i]), (i-1,thickness[1][i-1]), (0,255,0), 2)

    cv2.line(img, (maxThick[1],thickness[0][maxThick[1]]), (maxThick[1],thickness[0][maxThick[1]]+maxThick[0]), (255,0,255), 2)
    """cv2.putText(img, 'Max Thickness = {}'.format(maxThick[0]), (150, 55) , cv2.FONT_HERSHEY_SIMPLEX , 1,(0, 0, 255) , 1, cv2.LINE_AA)
    cv2.putText(img, 'Mean Thickness = {}'.format(mean/meanCounter), (150, 90) , cv2.FONT_HERSHEY_SIMPLEX , 1,(0, 0, 255) , 1, cv2.LINE_AA)"""
    return(mean/meanCounter)


def clcThickness(img,thickness,poli,maxThick):
    mean=0
    meanCounter=0
    start=int(img.shape[1]/3)
    end=start*2
    for i in range (1,len(thickness[0])):
        if(i>=start and i<=end):
            cv2.line(img, (i,thickness[0][i]), (i-1,thickness[0][i-1]), (0,0,255), 2)
            cv2.line(img, (i,thickness[1][i]), (i-1,thickness[1][i-1]), (0,0,255), 2)
            if(thickness[1][i]-thickness[0][i]>maxThick[0]):
                maxThick[0]=thickness[1][i]-thickness[0][i]
                maxThick[1]=i
            img[int(poli[0]),int(poli[1])]=[0,255,255]
            mean=thickness[1][i]-thickness[0][i]+mean
            meanCounter=meanCounter+1
        else:
            cv2.line(img, (i,thickness[0][i]), (i-1,thickness[0][i-1]), (0,255,0), 2)
            cv2.line(img, (i,thickness[1][i]), (i-1,thickness[1][i-1]), (0,255,0), 2)

    cv2.line(img, (maxThick[1],thickness[0][maxThick[1]]), (maxThick[1],thickness[0][maxThick[1]]+maxThick[0]), (255,0,255), 2)
    """cv2.putText(img, 'Max Thickness = {}'.format(maxThick[0]), (150, 55) , cv2.FONT_HERSHEY_SIMPLEX , 1,(0, 0, 255) , 1, cv2.LINE_AA)
    cv2.putText(img, 'Mean Thickness = {}'.format(mean/meanCounter), (150, 90) , cv2.FONT_HERSHEY_SIMPLEX , 1,(0, 0, 255) , 1, cv2.LINE_AA)"""
    return(mean/meanCounter)

def normFunc(m,x,y):
    n=y-m*x



def getPoliThickness(img,showImg,der,pol,start,end):
    borders=[]
    for i in range(start,end):
        element=[]
        if(i%5==0):
            m=der(i)
            element.append(i)
            if(m!=0):
                mNorm=-1/m
                y=pol(i)
                n=y-mNorm*i
                Yup=y
                X=int((Yup-n)/mNorm)
                print(m,mNorm)

                Xup=X
                element.append([Yup,Xup])
                Ydown=y+1
                X=int((Ydown-n)/mNorm)
                ignore=0
                while(img[int(Ydown)][int(X)][1]==255 or ignore <25):
                    ignore=ignore+1
                    Ydown=Ydown+1
                    X=int((Ydown-n)/mNorm)
                Xdown=X
                element.append([Ydown,Xdown])

                len=abs(Xup-Xdown)
                hei=abs(Ydown-Yup)

                thc=np.sqrt(len*len+hei*hei)
                element.append(thc)
                borders.append(element)
            else:
                pass
    return borders


def clcPoli(img,borders):
    counter=0
    for i in range(1,len(borders)):
        cv2.line(img, (int(borders[i][1][1]),int(borders[i][1][0])), (int(borders[i-1][1][1]),int(borders[i-1][1][0])), (0,0,255), 2)
        cv2.line(img, (int(borders[i][2][1]),int(borders[i][2][0])), (int(borders[i-1][2][1]),int(borders[i-1][2][0])), (0,0,255), 2)
        counter=counter+1
    max_value = max(borders, key=lambda x: x[3])
    max_index = borders.index(max_value)
    cnt=0
    sum=0
    for element in borders:
        if(cnt%1==0):
            if(element!=borders[max_index]):
                cv2.line(img, (int(element[1][1]),int(element[1][0])), (int(element[2][1]),int(element[2][0])), (255,255,0), 1)
            else:
                cv2.line(img, (int(element[1][1]),int(element[1][0])), (int(element[2][1]),int(element[2][0])), (255,0,255), 2)
        elif(element==borders[max_index]):
            cv2.line(img, (int(element[1][1]),int(element[1][0])), (int(element[2][1]),int(element[2][0])), (255,0,255), 2)
        cnt=cnt+1
        sum=sum+element[3]


def upperBound(originalPath,resultPath):

    maxThick=[0,0]
    originalImg = cv2.imread(originalPath)
    resultImg = cv2.imread(resultPath)


    resultGray=cv2.cvtColor(resultImg,cv2.COLOR_BGR2GRAY)
    ret, resultThresh = cv2.threshold(resultGray, 50, 255, 0)

    contoursInter, hierarchy = cv2.findContours(resultThresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    maxInter = max(contoursInter, key = cv2.contourArea)
    cntI=0
    cntJ=0

    cv2.drawContours(resultImg, [maxInter], -1, (0, 255, 0), thickness=-1)


    thickness = getBorders(resultImg,1)



    pol=np.arange(0,resultImg.shape[1])
    coefficients = np.polyfit(pol,thickness[0], 12)

    p = np.poly1d(coefficients)
    y_fit = p(pol)
    print(p)
    cnt=0
    for i in y_fit:
        y_fit[cnt]=int(y_fit[cnt])
        cnt=cnt+1

    showImg=originalImg.copy()

    for i,j in enumerate(y_fit):
        showImg[int(j)][i]=[255,0,0]
        showImg[int(j)+1][i]=[255,0,0]


    cv2.imshow('xx',showImg)
    cv2.waitKey(0)

    mean=clcThickness(showImg,thickness,y_fit,maxThick)
    p_derivative = np.polyder(p)


    showImgPoli=originalImg.copy()
    polBor=getPoliThickness(resultImg,showImgPoli,p_derivative,p)
    clcPoli(showImgPoli,polBor)



    return showImg
    #mean=mean/meanCounter

def forInterval(originalPath,resultPath):
    maxThick=[0,0]
    originalImg = cv2.imread(originalPath)
    resultImg = cv2.imread(resultPath)


    resultGray=cv2.cvtColor(resultImg,cv2.COLOR_BGR2GRAY)
    ret, resultThresh = cv2.threshold(resultGray, 50, 255, 0)

    contoursInter, hierarchy = cv2.findContours(resultThresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    maxInter = max(contoursInter, key = cv2.contourArea)
    cntI=0
    cntJ=0

    cv2.drawContours(resultImg, [maxInter], -1, (0, 255, 0), thickness=-1)
    thickness = getBorders(resultImg,1)

    return thickness

def showInterval(originalImg,thickness,intervalStart,intervalSize):
    cv2.line(originalImg, (intervalStart,int(thickness[0][intervalStart])), (intervalStart,int(thickness[1][intervalStart])), (255,255,0), 1)
    cv2.line(originalImg, (intervalStart+intervalSize,int(thickness[0][intervalStart+intervalSize])), (intervalStart+intervalSize,int(thickness[1][intervalStart+intervalSize])), (255,255,0), 1)
    return originalImg

def retToGuiInterval(originalPath,resultPath,start,size):


    maxThick=[0,0]
    originalImg = cv2.imread(originalPath)
    resultImg = cv2.imread(resultPath)


    resultGray=cv2.cvtColor(resultImg,cv2.COLOR_BGR2GRAY)
    ret, resultThresh = cv2.threshold(resultGray, 50, 255, 0)

    contoursInter, hierarchy = cv2.findContours(resultThresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    maxInter = max(contoursInter, key = cv2.contourArea)
    cntI=0
    cntJ=0

    cv2.drawContours(resultImg, [maxInter], -1, (0, 255, 0), thickness=-1)


    thickness = getBorders(resultImg,1)



    pol=np.arange(0,resultImg.shape[1])
    coefficients = np.polyfit(pol,thickness[0], 12)
    p = np.poly1d(coefficients)
    y_fit = p(pol)
    #print(p)
    cnt=0
    for i in y_fit:
        y_fit[cnt]=int(y_fit[cnt])
        cnt=cnt+1

    showImg=originalImg.copy()
    mean=clcThicknessInterval(showImg,thickness,y_fit,maxThick,start,size)
    p_derivative = np.polyder(p)


    showImgPoli=originalImg.copy()
    polBor=getPoliThickness(resultImg,showImgPoli,p_derivative,p,start,start+size)
    clcPoli(showImgPoli,polBor)

    #perpix=6000/804
    perpix=1
    mean=mean*perpix
    maxThick[0]=maxThick[0]*perpix
    return showImgPoli,mean,maxThick[0]


def retToGui(originalPath,resultPath):


    maxThick=[0,0]
    originalImg = cv2.imread(originalPath)
    resultImg = cv2.imread(resultPath)


    resultGray=cv2.cvtColor(resultImg,cv2.COLOR_BGR2GRAY)
    ret, resultThresh = cv2.threshold(resultGray, 50, 255, 0)

    contoursInter, hierarchy = cv2.findContours(resultThresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    maxInter = max(contoursInter, key = cv2.contourArea)
    cntI=0
    cntJ=0

    cv2.drawContours(resultImg, [maxInter], -1, (0, 255, 0), thickness=-1)


    thickness = getBorders(resultImg,1)



    pol=np.arange(0,resultImg.shape[1])
    coefficients = np.polyfit(pol,thickness[0], 12)
    p = np.poly1d(coefficients)
    y_fit = p(pol)
    cnt=0
    for i in y_fit:
        y_fit[cnt]=int(y_fit[cnt])
        cnt=cnt+1

    showImg=originalImg.copy()
    mean=clcThickness(showImg,thickness,y_fit,maxThick)
    p_derivative = np.polyder(p)


    showImgPoli=originalImg.copy()
    polBor=getPoliThickness(resultImg,showImgPoli,p_derivative,p,int(resultImg.shape[1]/3),int(2*resultImg.shape[1]/3))
    clcPoli(showImgPoli,polBor)

    perpix=6000/804
    mean=mean*perpix
    maxThick[0]=maxThick[0]*perpix
    return showImgPoli,mean,maxThick[0]
