import os
import cv2
import time
import procesamiento_vision as pv
import contrato_datos as cd

# 1. Creación automática de la jerarquía del dataset
os.makedirs("dataset/GOOD", exist_ok=True)
os.makedirs("dataset/DEFECTIVE", exist_ok=True)

def main():
    # 2. Inicialización de la cámara (EMEET S600)
    camara = cv2.VideoCapture(0)
    camara.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
    camara.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)
    
    print("[INFO] Iniciando EMEET S600...")
    time.sleep(2) # Tiempo para que el lente enfoque automáticamente
    
    # 3. Carga de la plantilla para el Auto-Alineamiento
    pv.cargar_plantilla("template.jpg")
    
    print("[Controles] 'P': Emitir JSON | 'G': Guardar GOOD | 'D': Guardar DEFECTIVE | 'Q': Salir")

    while True:
        exito, frame = camara.read()
        if not exito:
            print("[ERROR] No se pudo leer la cámara.")
            break

        alto, ancho, _ = frame.shape
        centro_x, centro_y = ancho // 2, alto // 2

        # 4. Evaluación de Alineamiento (Template Matching)
        alineado, ubicacion = pv.detectar_alineamiento(frame)

        if alineado:
            # 5. Procesamiento Matemático y Contrato de Datos
            roi_224, coordenadas, features, mascara = pv.procesar_frame(frame, centro_x, centro_y)
            payload = cd.generar_payload(coordenadas, features)

            # 6. Visualización e Interfaz
            cv2.rectangle(frame, (coordenadas[0], coordenadas[1]), 
                         (coordenadas[0]+224, coordenadas[1]+224), (0, 255, 0), 2)
            cv2.imshow("Tensor Edge AI (224x224)", roi_224)
            cv2.imshow("Filtro HSV", mascara)
            
            # 7. Control de Teclado y Dataset
            tecla = cv2.waitKey(1) & 0xFF
            
            if tecla == ord('p'):
                cd.imprimir_contrato(payload)
                
            elif tecla == ord('g'):
                nombre = f"dataset/GOOD/condensador_ok_{int(time.time())}.jpg"
                cv2.imwrite(nombre, roi_224)
                print(f"[DATASET] Imagen registrada: {nombre}")
                
            elif tecla == ord('d'):
                nombre = f"dataset/DEFECTIVE/condensador_fail_{int(time.time())}.jpg"
                cv2.imwrite(nombre, roi_224)
                print(f"[DATASET] Imagen registrada: {nombre}")
                
        else:
            # Mensaje en pantalla si no hay pieza detectada
            cv2.putText(frame, "Esperando pieza...", (50, 50), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        # Mostrar la vista general de la máquina
        cv2.imshow("Módulo de Vision", frame)

        # Tecla de salida de emergencia
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # 8. Cierre y liberación de hardware
    camara.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()