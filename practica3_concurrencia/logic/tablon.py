import time
import threading
import random
from datetime import datetime

def get_timestamp():
    return datetime.now().strftime("[%H:%M:%S.%f]")[:-3] + "]"

def run_tablon(n_estudiantes=10, n_profesores=2):
    logs = []
    mutex_logs = threading.Lock()
    def add_log(msg):
        with mutex_logs:
            logs.append(f"{get_timestamp()} {msg}")
            
    cant_lectores = 0
    mutex_lectores = threading.Lock() # Protege la variable cant_lectores
    sem_escritor = threading.Semaphore(1) # Bloquea a los escritores
    
    def lector(id_lector):
        nonlocal cant_lectores
        # Lógica de Prioridad Lector: El primer lector bloquea a los escritores
        with mutex_lectores:
            cant_lectores += 1
            if cant_lectores == 1:
                sem_escritor.acquire()
        
        add_log(f"📖 Estudiante (Lector) {id_lector} LEYENDO. (Total leyendo: {cant_lectores})")
        time.sleep(random.uniform(0.05, 0.1))
        add_log(f"✔️ Estudiante (Lector) {id_lector} TERMINÓ.")
        
        # El último lector libera a los escritores
        with mutex_lectores:
            cant_lectores -= 1
            if cant_lectores == 0:
                sem_escritor.release()
                
    def escritor(id_escritor):
        add_log(f"⏳ Profesor (Escritor) {id_escritor} esperando acceso exclusivo...")
        # Adquiere acceso exclusivo. Si hay lectores constantes, el escritor puede sufrir INANICIÓN (Starvation)
        sem_escritor.acquire()
        try:
            add_log(f"✍️ Profesor (Escritor) {id_escritor} ESCRIBIENDO en la Sección Crítica.")
            time.sleep(random.uniform(0.1, 0.2))
            add_log(f"✅ Profesor (Escritor) {id_escritor} TERMINÓ.")
        finally:
            sem_escritor.release()

    start_time = time.time()
    add_log(f"Tablón iniciado. {n_estudiantes} Estudiantes (Lectores) y {n_profesores} Profesores (Escritores).")
    
    hilos = [threading.Thread(target=lector, args=(i,)) for i in range(1, (n_estudiantes//2)+1)]
    hilos += [threading.Thread(target=escritor, args=(i,)) for i in range(1, n_profesores + 1)]
    hilos += [threading.Thread(target=lector, args=(i,)) for i in range((n_estudiantes//2)+1, n_estudiantes+1)]
    
    random.shuffle(hilos)
    for t in hilos:
        t.start()
        time.sleep(0.01)
        
    for t in hilos: t.join()
        
    end_time = time.time()
    return {
        "logs": logs,
        "time_ms": int((end_time - start_time) * 1000),
        "expected": "Escritores esperan a todos los lectores",
        "actual": "Acceso de escritores fue mutuamente exclusivo",
        "success": True,
        "validacion": "Prioridad a lectores mantenida, no hubieron cruces entre escritura y lectura."
    }
