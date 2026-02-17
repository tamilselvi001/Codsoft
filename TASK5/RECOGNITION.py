import cv2
import os
import numpy as np

name_map = {
    "zoho": "Sridhar Vembu",
    "facebook": "Sheryl Sandberg",
    "canva": "Melanie Perkins"
}

face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
dataset_path = "dataset"

faces = []
labels = []
names = []
label_id = 0

print("Training started...")

for folder_name in os.listdir(dataset_path):
    folder_path = os.path.join(dataset_path, folder_name)

    if not os.path.isdir(folder_path):
        continue

    real_name = name_map.get(folder_name, folder_name)
    names.append(real_name)

    count = 0
    for img_name in os.listdir(folder_path):
        img_path = os.path.join(folder_path, img_name)
        img = cv2.imread(img_path)

        if img is None:
            continue

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        detected_faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in detected_faces:
            face = gray[y:y+h, x:x+w]
            face = cv2.resize(face, (200, 200))
            face = cv2.GaussianBlur(face, (5, 5), 0)

            faces.append(face)
            labels.append(label_id)
            count += 1

    print(f"{real_name} faces trained: {count}")
    label_id += 1

faces = np.array(faces)
labels = np.array(labels)

print("\nTotal faces trained:", len(faces))
print("Persons:", names)

recognizer = cv2.face.LBPHFaceRecognizer_create(
    radius=1,
    neighbors=8,
    grid_x=8,
    grid_y=8
)

recognizer.train(faces, labels)

print("Training completed")
print("Press Q to quit")
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    detected = face_cascade.detectMultiScale(gray_frame, 1.3, 5)

    for (x, y, w, h) in detected:
        face = gray_frame[y:y+h, x:x+w]
        face = cv2.resize(face, (200, 200))
        face = cv2.GaussianBlur(face, (5, 5), 0)

        label, confidence = recognizer.predict(face)

        if confidence < 70:
            text = names[label]
        else:
            text = "Unknown"

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, text, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    cv2.imshow("Face Recognition", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
