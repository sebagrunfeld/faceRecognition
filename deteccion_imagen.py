import cv2
import dlib
import face_recognition

print(cv2.__version__)
print(dlib.__version__)
print(face_recognition.__version__)

# Ruta a la imagen 
ruta_imagen = 'img/almiron-enciso.jpg'

imagen_detectar = cv2.imread(ruta_imagen)

cv2.imshow('Imagen', imagen_detectar)

ubicacion_caras = face_recognition.face_locations(imagen_detectar,model='hog')

print('Hay {} caras encontradas en esta imagen'.format(len(ubicacion_caras))) 

for index,ubicacion_cara_actual in enumerate(ubicacion_caras):
    arriba,derecha,abajo,izquierda= ubicacion_cara_actual
    print('Cara encontrada {} arriba:{},derecha:{},abajo:{},izquierda:{}'.format(index+1,arriba,derecha,abajo,izquierda))
    imagen_caras = imagen_detectar[arriba:abajo,izquierda:derecha]
    cv2.imshow('Cara '+str(index+1),imagen_caras)
    
cv2.waitKey(0)
cv2.destroyAllWindows()