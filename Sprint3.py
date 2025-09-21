import cv2
print("Script iniciado...")

face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

if face_cascade.empty():
    print("ERRO CRÍTICO: O arquivo de cascade não foi carregado. Verifique o nome e o local do arquivo.")
    exit()
else:
    print("Arquivo XML carregado com sucesso!")

print("Acessando a webcam (indice 0)...")
cap = cv2.VideoCapture(0) 


if not cap.isOpened():
    print("ERRO CRÍTICO: Não foi possível acessar a câmera. Verifique se ela não está sendo usada por outro programa (Zoom, Discord, etc) ou tente mudar o número em VideoCapture(0) para 1.")
    exit()
else:
    print("webcam acessada com sucesso!")

print("Entrando no loop principal...")
while True:
    ret, frame = cap.read()
    
    if not ret:
        print("ERRO: Falha ao capturar o frame da câmera. O loop será interrompido.")
        break
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    cv2.imshow("Detector de Rosto com Haar Cascade", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Tecla 'q' pressionada. Saindo do loop.")
        break

print("Saindo do loop...")
cap.release()
print("webcam liberada.")
cv2.destroyAllWindows()
print("Janelas fechadas. Script finalizado.")