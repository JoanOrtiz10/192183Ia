from ultralytics import YOLO
import cv2

# Cargar el modelo
model = YOLO("best.pt")

# Abrir cámara (prueba con 0, 1 o 2 si no funciona)
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("No se pudo abrir la cámara")
    exit()

print("Cámara abierta correctamente")

while True:
    # Capturar imagen
    ret, frame = cap.read()

    if not ret:
        print("No se pudo capturar la imagen")
        break

    # Realizar detección
    results = model(frame)

    for result in results:
        boxes = result.boxes

        for box in boxes:
            # Coordenadas de la caja
            x1, y1, x2, y2 = box.xyxy[0]
            x1, y1, x2, y2 = map(int, [x1, y1, x2, y2])

            # Confianza y clase
            confidence = float(box.conf[0])
            class_id = int(box.cls[0])
            class_name = model.names[class_id]

            if confidence > 0.8:
                color = (0, 255, 0)

                # Dibujar rectángulo
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

                # Texto
                text = f"{class_name} {confidence:.2f}"

                cv2.putText(
                    frame,
                    text,
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    color,
                    2
                )

    # Mostrar imagen
    cv2.imshow("Deteccion", frame)

    # Salir con q
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()