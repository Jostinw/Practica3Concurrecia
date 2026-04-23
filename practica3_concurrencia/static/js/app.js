document.addEventListener('DOMContentLoaded', () => {
    // Navigation Logic
    const navBtns = document.querySelectorAll('.nav-btn');
    const sections = document.querySelectorAll('.view-section');

    navBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            // Reset active state for buttons
            navBtns.forEach(b => {
                b.classList.remove('active-btn', 'bg-blue-600');
                b.classList.add('hover:bg-gray-700');
            });
            
            // Set active state for clicked button
            btn.classList.add('active-btn', 'bg-blue-600');
            btn.classList.remove('hover:bg-gray-700');

            // Show matching section
            const target = btn.dataset.target;
            sections.forEach(s => {
                s.classList.add('hidden');
                s.classList.remove('active-view');
            });
            document.getElementById(target).classList.remove('hidden');
            document.getElementById(target).classList.add('active-view');

            resetDashboard();
        });
    });

    // Custom toggle logic
    const toggleInput = document.getElementById('use-mutex');
    if (toggleInput) {
        toggleInput.addEventListener('change', function() {
            const dot = this.parentElement.querySelector('.dot');
            if (this.checked) {
                dot.classList.add('translate-x-6', 'bg-blue-500');
                dot.classList.remove('bg-gray-400');
            } else {
                dot.classList.remove('translate-x-6', 'bg-blue-500');
                dot.classList.add('bg-gray-400');
            }
        });
    }

    function resetDashboard() {
        document.getElementById('time-ms').textContent = '0 ms';
        document.getElementById('expected-res').textContent = '--';
        document.getElementById('actual-res').textContent = '--';
        document.getElementById('validacion-res').textContent = '--';
        document.getElementById('actual-res').className = 'font-medium text-green-400';
        document.getElementById('validacion-res').className = 'font-medium text-purple-400';
        document.getElementById('terminal-logs').innerHTML = '<div class="text-blue-400">> Listo para ejecutar.</div>';
    }

    function addLog(msg, colorClass="text-green-400") {
        const term = document.getElementById('terminal-logs');
        const div = document.createElement('div');
        div.className = colorClass;
        div.textContent = `> ${msg}`;
        term.appendChild(div);
        term.scrollTop = term.scrollHeight;
    }

    async function executeApi(endpoint, payload = null) {
        const btns = document.querySelectorAll('.btn-run');
        btns.forEach(b => b.disabled = true);
        
        document.getElementById('terminal-logs').innerHTML = '';
        addLog("Enviando petición al servidor Flask...", "text-yellow-400");
        document.getElementById('time-ms').textContent = '...';
        
        try {
            const options = {
                method: 'POST', // Ahora todo es POST
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload || {})
            };
            
            const res = await fetch(endpoint, options);
            const data = await res.json();
            
            document.getElementById('time-ms').textContent = `${data.time_ms} ms`;
            document.getElementById('expected-res').textContent = data.expected;
            document.getElementById('actual-res').textContent = data.actual;
            document.getElementById('validacion-res').textContent = data.validacion || '--';
            document.getElementById('actual-res').className = data.success ? 'font-medium text-green-400' : 'font-medium text-red-400';
            document.getElementById('validacion-res').className = data.success ? 'font-medium text-green-300' : 'font-medium text-red-400';
            
            data.logs.forEach(log => addLog(log, data.success ? "text-green-300" : "text-yellow-300"));
            
        } catch (error) {
            addLog(`Error de conexión: ${error.message}`, "text-red-500");
        } finally {
            btns.forEach(b => b.disabled = false);
        }
    }

    document.getElementById('btn-run-ej1').addEventListener('click', () => {
        const payload = {
            use_mutex: document.getElementById('use-mutex').checked,
            n_hilos: parseInt(document.getElementById('ej1-hilos').value),
            m_ventas: parseInt(document.getElementById('ej1-ventas').value)
        };
        executeApi('/api/ejercicio1', payload);
    });
    
    document.getElementById('btn-run-ej2').addEventListener('click', () => {
        const payload = {
            n_maquinas: parseInt(document.getElementById('ej2-maquinas').value),
            n_atletas: parseInt(document.getElementById('ej2-atletas').value)
        };
        executeApi('/api/ejercicio2', payload);
    });

    document.getElementById('btn-run-ej3').addEventListener('click', () => {
        const payload = {
            capacidad_vitrina: parseInt(document.getElementById('ej3-capacidad').value),
            total_panes: parseInt(document.getElementById('ej3-panes').value)
        };
        executeApi('/api/ejercicio3', payload);
    });

    document.getElementById('btn-run-ej4').addEventListener('click', () => {
        const payload = {
            n_estudiantes: parseInt(document.getElementById('ej4-lectores').value),
            n_profesores: parseInt(document.getElementById('ej4-escritores').value)
        };
        executeApi('/api/ejercicio4', payload);
    });

    document.getElementById('btn-run-ej5').addEventListener('click', () => {
        const payload = {
            n_hilos: parseInt(document.getElementById('ej5-hilos').value)
        };
        executeApi('/api/ejercicio5', payload);
    });
});
