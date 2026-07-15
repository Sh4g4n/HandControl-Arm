import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3' 

import cv2
import serial
import time
import math
from cvzone.HandTrackingModule import HandDetector

# configura la comunicazione con ESP32
arduino_port = 'COM5' 
try:
    esp32 = serial.Serial(port=arduino_port, baudrate=115200, timeout=.1)
    time.sleep(2)
    print(f"Connesso con successo a {arduino_port}")
except Exception as e:
    print(f"Modalità Demo attivata (Nessun ESP32 rilevato).")
    esp32 = None

detector = HandDetector(maxHands=1, detectionCon=0.7)
cap = cv2.VideoCapture(0)
time.sleep(1) 

pTime = 0 
nomi_dita = ["POLLICE", "INDICE", "MEDIO", "ANULARE", "MIGNOLO"]

# connessioni dello scheletro della mano
connessioni_mano = [
    (0, 1), (1, 2), (2, 3), (3, 4),        # Pollice
    (0, 5), (5, 6), (6, 7), (7, 8),        # Indice
    (9, 10), (10, 11), (11, 12),           # Medio
    (13, 14), (14, 15), (15, 16),          # Anulare
    (0, 17), (17, 18), (18, 19), (19, 20), # Mignolo
    (5, 9), (9, 13), (13, 17)              # Palmo
]

while True:
    success, img = cap.read()
    if not success:
        continue

    img = cv2.flip(img, 1)
    h, w, c = img.shape
    
    # rilevamento della mano senza grafica nativa viola
    hands, img = detector.findHands(img, draw=False, flipType=False)

    
    cv2.rectangle(img, (0, 0), (w, 65), (15, 15, 15), cv2.FILLED)
    cv2.line(img, (0, 65), (w, 65), (0, 255, 255), 2) 
    
    
    titolo = "INTERFACCIA DI CONTROLLO NEUROMORFICO"
    cv2.putText(img, titolo, (15, 40), cv2.FONT_HERSHEY_TRIPLEX, 0.52, (0, 255, 255), 1, cv2.LINE_AA)

    dita_stato = [0, 0, 0, 0, 0]

    if hands:
        mano_rilevata = hands[0]
        bbox = mano_rilevata["bbox"] 
        lm_list = mano_rilevata["lmList"] 
        dita_aperte = detector.fingersUp(mano_rilevata)
        dita_stato = [1 - x for x in dita_aperte]

        if esp32:
            stringa_dati = ",".join(map(str, dita_stato)) + "\n"
            esp32.write(bytes(stringa_dati, 'utf-8'))

        
        for p1, p2 in connessioni_mano:
            x1, y1 = lm_list[p1][0], lm_list[p1][1]
            x2, y2 = lm_list[p2][0], lm_list[p2][1]
            cv2.line(img, (x1, y1), (x2, y2), (0, 255, 0), 2, cv2.LINE_AA) 

        for lm in lm_list:
            cx, cy = lm[0], lm[1]
            cv2.circle(img, (cx, cy), 5, (0, 0, 255), cv2.FILLED) 

        
        x, y, bw, bh = bbox
        color_neon = (0, 255, 0) if sum(dita_stato) == 0 else (0, 0, 255) 
        length = 20
        t = 3
        cv2.line(img, (x, y), (x + length, y), color_neon, t)
        cv2.line(img, (x, y), (x, y + length), color_neon, t)
        cv2.line(img, (x + bw, y), (x + bw - length, y), color_neon, t)
        cv2.line(img, (x + bw, y), (x + bw, y + length), color_neon, t)
        cv2.line(img, (x, y + bh), (x + length, y + bh), color_neon, t)
        cv2.line(img, (x, y + bh), (x, y + bh - length), color_neon, t)
        cv2.line(img, (x + bw, y + bh), (x + bw - length, y + bh), color_neon, t)
        cv2.line(img, (x + bw, y + bh), (x + bw, y + bh - length), color_neon, t)

        
        for i, stato in enumerate(dita_stato):
            bx = w - 110 + (i * 20)
            by_bottom = h - 100
            by_top = h - 220
            
            cv2.rectangle(img, (bx, by_top), (bx + 12, by_bottom), (50, 50, 50), cv2.FILLED)
            
            if stato == 1: 
                cv2.rectangle(img, (bx, by_bottom - 120), (bx + 12, by_bottom), (0, 0, 240), cv2.FILLED)
                color_text = (0, 0, 255)
            else: 
                cv2.rectangle(img, (bx, by_bottom - 20), (bx + 12, by_bottom), (0, 220, 0), cv2.FILLED)
                color_text = (0, 255, 0)
                
            cv2.putText(img, nomi_dita[i][:1], (bx + 2, by_bottom + 15), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.35, color_text, 1, cv2.LINE_AA)

        
        stringa_stampa = ",".join(map(str, dita_stato))
        cv2.putText(img, f"TX -> ESP32: [{stringa_stampa}]", (20, h - 20), 
                    cv2.FONT_HERSHEY_PLAIN, 1.2, (0, 255, 0), 1, cv2.LINE_AA)

    else:
        cv2.putText(img, "SYS_STATUS: IN ATTESA DI INPUT CINEMATICO...", (20, h - 20), 
                    cv2.FONT_HERSHEY_PLAIN, 1.1, (0, 150, 255), 1, cv2.LINE_AA)

    # Contatore FPS
    cTime = time.time()
    fps = 1 / (cTime - pTime) if (cTime - pTime) > 0 else 0
    pTime = cTime
    cv2.putText(img, f"FPS: {int(fps)}", (w - 105, 40), 
                cv2.FONT_HERSHEY_PLAIN, 1.1, (0, 255, 255), 1, cv2.LINE_AA)

    cv2.imshow("Controllo Robotico Avanzato via IA", img)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
if esp32: esp32.close()