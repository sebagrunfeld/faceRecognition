import cv2
import dlib
import face_recognition



imagen_almiron = face_recognition.load_image_file('img/almiron.jpg')
almiron_codificacion = face_recognition.face_encodings(imagen_almiron)[0]

imagen_enciso = face_recognition.load_image_file('img/enciso.jpg')
enciso_codificacion = face_recognition.face_encodings(imagen_enciso)[0]

caras_conocidas = [almiron_codificacion,enciso_codificacion]
nombres_de_caras = ["Miguel Almiron","Julio Enciso"]


# Ruta a la imagen 
ruta_imagen = 'img/almiron-enciso.jpg'

imagen_a_reconocer = cv2.imread(ruta_imagen)

cv2.imshow('Imagen', imagen_a_reconocer)

ubicacion_caras = face_recognition.face_locations(imagen_a_reconocer,model='hog')

caras_codificadas= face_recognition.face_encodings(imagen_a_reconocer,ubicacion_caras)

print('Hay {} caras encontradas en esta imagen'.format(len(ubicacion_caras))) 

for ubicacion_cara_actual, codificacion_actual in zip(ubicacion_caras, caras_codificadas):
    arriba, derecha, abajo, izquierda = ubicacion_cara_actual

    coincidencias = face_recognition.compare_faces(caras_conocidas, codificacion_actual)
    nombre_de_persona = 'Cara desconocida'
    
    if True in coincidencias:
        primera_coincidencia = coincidencias.index(True)
        nombre_de_persona = nombres_de_caras[primera_coincidencia]

    cv2.rectangle(imagen_a_reconocer, (izquierda, arriba), (derecha, abajo), (255, 0, 0), 2)
    fuente = cv2.FONT_HERSHEY_DUPLEX
    cv2.putText(imagen_a_reconocer, nombre_de_persona, (izquierda, abajo + 20), fuente, 0.5, (255, 255, 255), 1)
    
    imagen_caras = imagen_a_reconocer[arriba:abajo,izquierda:derecha]
    cv2.imshow('Caras reconocidas ',imagen_a_reconocer)
    
cv2.waitKey(0)
cv2.destroyAllWindows()