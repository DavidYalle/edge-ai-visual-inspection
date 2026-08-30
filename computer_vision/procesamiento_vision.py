import cv2
import numpy as np

# Variable global para almacenar la imagen de referencia en memoria
plantilla_referencia = None

def cargar_plantilla(ruta="template.jpg"):
    global plantilla_referencia
    # Cargamos la imagen en escala de grises para aligerar el cálculo
    plantilla_referencia = cv2.imread(ruta, cv2.IMREAD_GRAYSCALE)
    if plantilla_referencia is None:
        print("[ADVERTENCIA] No se encontró 'template.jpg'. El auto-alineamiento fallará.")

def detectar_alineamiento(frame):
    global plantilla_referencia
    if plantilla_referencia is None:
        return False, None

    frame_gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Ejecución matemática del Template Matching
    resultado = cv2.matchTemplate(frame_gris, plantilla_referencia, cv2.TM_CCOEFF_NORMED)
    _, max_val, _, max_loc = cv2.minMaxLoc(resultado)
    
    # Si la coincidencia visual supera el 85%, consideramos que la pieza está en posición
    if max_val > 0.85:
        # max_loc entrega las coordenadas (x, y) donde se encontró el condensador
        return True, max_loc 
    
    return False, None

def procesar_frame(frame, centro_x, centro_y):
    # 1. Extracción Estricta del ROI (224x224 px)
    inicio_y = centro_y - 112
    inicio_x = centro_x - 112
    roi_224 = frame[inicio_y:inicio_y+224, inicio_x:inicio_x+224]
    
    # 2. Conversión a HSV para inmunidad lumínica
    hsv_roi = cv2.cvtColor(roi_224, cv2.COLOR_BGR2HSV)
    
    # 3. Máscaras de filtrado preliminar (Óxido / Fugas)
    umbral_bajo = np.array([10, 100, 20])
    umbral_alto = np.array([25, 255, 255])
    mascara_oxido = cv2.inRange(hsv_roi, umbral_bajo, umbral_alto)
    
    # 4. Cuantificación
    area_defecto = cv2.countNonZero(mascara_oxido)
    features = []
    if area_defecto > 500:
        features.append("oxidacion_detectada: True")
    else:
        features.append("oxidacion_detectada: False")
        
    coordenadas = [inicio_x, inicio_y, 224, 224]
    
    return roi_224, coordenadas, features, mascara_oxido