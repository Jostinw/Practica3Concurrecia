import time
import threading
from datetime import datetime

def get_timestamp():
    return datetime.now().strftime("[%H:%M:%S.%f]")[:-3] + "]"

def run_taquilla(use_mutex, n_hilos=5, m_ventas=1000000):
    boletos_vendidos = 0
    mutex = threading.Lock()
    logs = []
    mutex_logs = threading.Lock()
    
    def add_log(msg):
        with mutex_logs:
            logs.append(f"{get_timestamp()} {msg}")

    def ejecutar_venta(id_hilo):
        nonlocal boletos_vendidos
        # Sección Crítica: boletos_vendidos += 1
        # Si use_mutex es False, ocurre una Condición de Carrera.
        for _ in range(m_ventas):
            if use_mutex:
                with mutex:
                    boletos_vendidos += 1
            else:
                boletos_vendidos += 1
        add_log(f"Hilo {id_hilo} terminó sus {m_ventas} ventas.")

    start_time = time.time()
    add_log(f"Iniciando Taquilla con {n_hilos} hilos y {m_ventas} ventas por hilo. {'(MUTEX ACTIVADO)' if use_mutex else '(CONDICIÓN DE CARRERA)'}")
    
    hilos = [threading.Thread(target=ejecutar_venta, args=(i,)) for i in range(1, n_hilos + 1)]
    for t in hilos: t.start()
    for t in hilos: t.join()
        
    end_time = time.time()
    expected = n_hilos * m_ventas
    success = (boletos_vendidos == expected)
    
    return {
        "logs": logs,
        "time_ms": int((end_time - start_time) * 1000),
        "expected": f"Ventas = {expected}",
        "actual": f"Ventas = {boletos_vendidos}",
        "success": success,
        "validacion": "Ventas esperadas == Ventas reales" if success else "Se perdieron ventas por condición de carrera."
    }
