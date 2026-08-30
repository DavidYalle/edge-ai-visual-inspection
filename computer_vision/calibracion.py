import cv2
import numpy as np
import glob

def calibrar_camara():
    # Dimensiones internas del tablero (intersecciones de los cuadros, no los cuadros en sí)
    columnas = 9
    filas = 6
    dimension_cuadro_mm = 25.0 # Medida física real de tu cuadro impreso
    
    # Criterios matemáticos de iteración
    criterios = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)

    # Preparación de las coordenadas teóricas ideales en el espacio 3D (Z = 0)
    puntos_teoricos = np.zeros((filas * columnas, 3), np.float32)
    puntos_teoricos[:, :2] = np.mgrid[0:columnas, 0:filas].T.reshape(-1, 2) * dimension_cuadro_mm

    puntos_3d = [] # Puntos reales en el espacio físico
    puntos_2d = [] # Puntos distorsionados detectados por la cámara (en píxeles)

    # Cargar todas las fotografías del tablero
    imagenes = glob.glob('calibracion_fotos/*.jpg')
    print(f"[INFO] Procesando {len(imagenes)} imágenes para calibración...")

    for fname in imagenes:
        img = cv2.imread(fname)
        gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # El algoritmo busca las esquinas del tablero
        exito, esquinas = cv2.findChessboardCorners(gris, (columnas, filas), None)

        if exito:
            puntos_3d.append(puntos_teoricos)
            # Refinar las coordenadas para mayor precisión
            esquinas_refinadas = cv2.cornerSubPix(gris, esquinas, (11, 11), (-1, -1), criterios)
            puntos_2d.append(esquinas_refinadas)

    # Cálculo final de la matriz de la cámara y coeficientes de distorsión
    ret, matriz_camara, distorsion, rvecs, tvecs = cv2.calibrateCamera(
        puntos_3d, puntos_2d, gris.shape[::-1], None, None
    )

    # Guardar los tensores matemáticos en archivos binarios de NumPy
    np.save('matriz_camara.npy', matriz_camara)
    np.save('coeficientes_distorsion.npy', distorsion)
    
    print("[ÉXITO] Calibración terminada. Archivos .npy generados.")

if __name__ == "__main__":
    calibrar_camara()