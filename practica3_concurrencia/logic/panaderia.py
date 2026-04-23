import time
import threading
import random
from datetime import datetime

def get_timestamp():
    return datetime.now().strftime("[%H:%M:%S.%f]")[:-3] + "]"

def run_panaderia(capacidad_vitrina=10, total_panes=20):
    logs = []
    mutex_logs = threading.Lock()
    def add_log(msg):
        with mutex_logs:
            logs.append(f"{get_timestamp()} {msg}")

    # Semáforos para el Patrón Productor-Consumidor
    espacios_vacios = threading.Semaphore(capacidad_vitrina)
    panes_listos = threading.Semaphore(0)
    # Mutex para proteger la estructura de datos (Buffer)
    mutex_vitrina = threading.Lock()
    vitrina = []
    
    consumidos = 0

    def panadero():
        for i in range(total_panes):
            pan = f"Pan-{i+1}"
            espacios_vacios.acquire() # Espera a que haya espacio
            with mutex_vitrina: # Sección Crítica: modificar la vitrina
                vitrina.append(pan)
                add_log(f"🥖 Panadero horneó {pan}. En vitrina: {len(vitrina)}/{capacidad_vitrina}")
            panes_listos.release() # Notifica que hay un pan listo
            time.sleep(random.uniform(0.01, 0.05))

    def cliente():
        nonlocal consumidos
        for i in range(total_panes):
            panes_listos.acquire() # Espera a que haya panes listos (Evita inanición por falta de producto)
            with mutex_vitrina: # Sección Crítica
                pan = vitrina.pop(0)
                consumidos += 1
                add_log(f"🛒 Cliente compró {pan}. En vitrina: {len(vitrina)}/{capacidad_vitrina}")
            espacios_vacios.release() # Notifica que liberó un espacio
            time.sleep(random.uniform(0.02, 0.08))

    start_time = time.time()
    add_log(f"Iniciando Panadería. A producir: {total_panes}. Capacidad vitrina: {capacidad_vitrina}.")
    
    t1 = threading.Thread(target=panadero)
    t2 = threading.Thread(target=cliente)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    
    end_time = time.time()
    success = (total_panes == consumidos)
    
    return {
        "logs": logs,
        "time_ms": int((end_time - start_time) * 1000),
        "expected": f"{total_panes} panes consumidos",
        "actual": f"{consumidos} panes consumidos",
        "success": success,
        "validacion": "Productor y Consumidor sincronizados perfectamente." if success else "Error de sincronización."
    }
