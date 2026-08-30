import numpy as np
import procesamiento_vision as pv

def test_dimensiones_roi():
    # 1. Simulación de la señal de entrada
    # Creamos una matriz negra de resolución 1080p (Alto, Ancho, Canales BGR)
    frame_simulado = np.zeros((1080, 1920, 3), dtype=np.uint8)
    
    # 2. Definición del centro teórico
    centro_x = 960
    centro_y = 540
    
    # 3. Ejecución del motor algorítmico aislado
    roi, coordenadas, features, mascara = pv.procesar_frame(frame_simulado, centro_x, centro_y)
    
    # 4. Asersiones (Puntos de control estricto)
    # Verifica que la matriz resultante (Tensor) mida 224x224 px con 3 canales
    assert roi.shape == (224, 224, 3), f"Fallo dimensional: El ROI mide {roi.shape}"
    
    # Verifica que el contrato de datos asigne los valores de ancho y alto correctos
    assert coordenadas[2] == 224, "Fallo en el contrato: Ancho incorrecto"
    assert coordenadas[3] == 224, "Fallo en el contrato: Alto incorrecto"
    
    # Verifica que las características (features) retornen una lista válida
    assert isinstance(features, list), "Fallo en estructura: Features no es una lista"