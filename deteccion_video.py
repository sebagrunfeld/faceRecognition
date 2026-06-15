# -*- coding: utf-8 -*-
"""

@author: sebag
"""

import cv2
import dlib
import face_recognition

#para capturar video de la webcam
captura_webcam = cv2.VideoCapture('videoprueba/alfaro.mp4')

ubicacion_caras = []

while True:
    ret,frame_actual = captura_webcam.read()
    frame_achicado = cv2.resize(frame_actual,(0,0),fx=0.25,fy=0.25)
    ubicacion_caras = face_recognition.face_locations(frame_achicado,number_of_times_to_upsample=2,model='hog')
    for index,ubicacion_cara_actual in enumerate(ubicacion_caras):
        arriba,derecha,abajo,izquierda= ubicacion_cara_actual
        arriba = arriba*4
        derecha=derecha*4
        izquierda=izquierda*4
        abajo=abajo*4
        print('Cara encontrada {} arriba:{},derecha:{},abajo:{},izquierda:{}'.format(index+1,arriba,derecha,abajo,izquierda))
        cv2.rectangle(frame_actual,(izquierda,arriba),(derecha,abajo),(0,0,255),2)
    cv2.imshow("Video Webcam ",frame_actual)
        
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    
captura_webcam.release()
cv2.destroyAllWindows()