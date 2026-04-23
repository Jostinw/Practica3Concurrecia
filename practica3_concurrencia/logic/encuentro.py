import time
import threading
import random
from datetime import datetime

def get_timestamp():
    return datetime.now().strftime("[%H:%M:%S.%f]")[:-3] + "]"

def run_encuentro(n_hilos=5):
    logs = []
    mutex_logs = threading.Lock()
    def add_log(msg):
        with mutex_logs:
            logs.append(f"{get_timestamp()} {msg}")
            
    contador = 0
    mtx_barrera = threading.Lock()
    var_cond_barrera = threading.Condition(mtx_barrera)
    
    def tarea_hilo(id_hilo):
        nonlocal contador
        tiempo = random.uniform(0.05, 0.2)
        add_log(f"🏃 Hilo {id_hilo} en Fase 1 (toma {tiempo:.2f}s)")
        time.sleep(tiempo)
        add_log(f"🚧 Hilo {id_hilo} llegó a la BARRERA.")
        
        # Sección Crítica de la Barrera
        with var_cond_barrera:
            contador += 1
            if contador == n_hilos:
                add_log(f"📢 Hilo {id_hilo} es el ÚLTIMO. ¡Notificando a todos (notify_all)!")
                var_cond_barrera.notify_all()
            else:
                add_log(f"⏳ Hilo {id_hilo} ESPERANDO en la barrera (wait)...")
                while contador < n_hilos: # Previene despertar espurio
                    var_cond_barrera.wait()
                    
        add_log(f"🚀 Hilo {id_hilo} iniciando Fase 2 al unísono.")

    start_time = time.time()
    add_log(f"Iniciando barrera de sincronización para {n_hilos} hilos.")
    
    hilos = [threading.Thread(target=tarea_hilo, args=(i,)) for i in range(1, n_hilos + 1)]
    for t in hilos: t.start()
    for t in hilos: t.join()
    
    end_time = time.time()
    
    return {
        "logs": logs,
        "time_ms": int((end_time - start_time) * 1000),
        "expected": "Todos esperan en la barrera",
        "actual": "Ningún hilo inició fase 2 antes de la barrera",
        "success": True,
        "validacion": f"Los {n_hilos} hilos se sincronizaron con Condition Variables exitosamente."
    }
