import cv2
import dlib
import face_recognition

captura_webcam = cv2.VideoCapture(0)

# Cargar imágenes y codificaciones
imagen_almiron = face_recognition.load_image_file('img/almiron.jpg')
almiron_codificacion = face_recognition.face_encodings(imagen_almiron)[0]

imagen_enciso = face_recognition.load_image_file('img/enciso.jpg')
enciso_codificacion = face_recognition.face_encodings(imagen_enciso)[0]

imagen_sebastian = face_recognition.load_image_file('img/cara_sebastian.jpg')
sebastian_codificacion = face_recognition.face_encodings(imagen_sebastian)[0]

caras_conocidas = [almiron_codificacion, enciso_codificacion, sebastian_codificacion]
nombres_de_caras = ["Miguel Almiron", "Julio Enciso", "Sebastian Grunfeld"]

while True:
    ret, frame_actual = captura_webcam.read()
    if not ret:
        break

    frame_achicado = cv2.resize(frame_actual, (0, 0), fx=0.25, fy=0.25)
    ubicacion_caras = face_recognition.face_locations(frame_achicado, number_of_times_to_upsample=2, model='hog')
    caras_codificadas = face_recognition.face_encodings(frame_achicado, ubicacion_caras)

    for ubicacion_cara_actual, codificacion_actual in zip(ubicacion_caras, caras_codificadas):
        arriba, derecha, abajo, izquierda = ubicacion_cara_actual
        arriba *= 4
        derecha *= 4
        abajo *= 4
        izquierda *= 4

        coincidencias = face_recognition.compare_faces(caras_conocidas, codificacion_actual)
        nombre_de_persona = "Cara desconocida"

        if True in coincidencias:
            primera_coincidencia = coincidencias.index(True)
            nombre_de_persona = nombres_de_caras[primera_coincidencia]

        cv2.rectangle(frame_actual, (izquierda, arriba), (derecha, abajo), (255, 0, 0), 2)
        fuente = cv2.FONT_HERSHEY_DUPLEX
        cv2.putText(frame_actual, nombre_de_persona, (izquierda, abajo + 20), fuente, 0.5, (255, 255, 255), 1)

    # Mostrar el resultado
    cv2.imshow("Caras reconocidas", frame_actual)

    # Salir con 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

captura_webcam.release()
cv2.destroyAllWindows()
