import { Pane } from 'https://cdn.skypack.dev/tweakpane@4.0.4'

//Tweakpane
const config = {
  theme: 'dark',
  hue: Math.floor(Math.random() * 359),
}

const ctrl = new Pane({
  title: 'Config',
  expanded: false,
})

const update = () => {
  document.documentElement.dataset.theme = config.theme
  document.documentElement.style.setProperty('--hue', config.hue)
}

const sync = (event) => {
  if (
    !document.startViewTransition ||
    event.target.controller.view.labelElement.innerText !== 'Theme'
  )
    return update()
  document.startViewTransition(() => update())
}

ctrl.addBinding(config, 'hue', {
  min: 0,
  max: 359,
  step: 1,
  label: 'hue',
})

ctrl.addBinding(config, 'theme', {
  label: 'Theme',
  options: {
    System: 'system',
    Light: 'light',
    Dark: 'dark',
  },
})

ctrl.on('change', sync)
update()

//Script para el modal
document.addEventListener('DOMContentLoaded', function() {
    const modalBtn = document.getElementById('modalBtn');
    const modal = document.getElementById('myModal');
    const span = document.getElementsByClassName('close')[0];
    
    // Manejar errores si los elementos no existen
    if (!modalBtn || !modal || !span) {
        console.error('Elementos del modal no encontrados');
        return;
    }
    
    // Abrir modal
    modalBtn.addEventListener('click', function(e) {
        modal.style.display = 'block';
    });
    
    // Cerrar cuando se hace clic en X
    span.onclick = function() {
        modal.style.display = 'none';
        document.querySelector('#myModal form').reset();
        const errorMessages = modal.querySelectorAll('.error-message');
        errorMessages.forEach(error => error.remove());
        
    };
    
    // Cerrar cuando se hace clic fuera
    window.onclick = function(event) {
        if (event.target === modal) {
            modal.style.display = 'none';
        }
    };
});


// Eliminar Credito
document.querySelectorAll('.boton-eliminar').forEach(boton => {
    boton.addEventListener('click', async function(event) {
        event.preventDefault();
        
        const id = this.dataset.id;
        const confirmar = confirm('¿Estás seguro de que deseas eliminar este crédito?');
        
        if (confirmar) {
            try {
                const response = await fetch(`/credits/${id}`, {
                    method: 'DELETE'
                });
                
                const result = await response.json();
                
                if (result.success) {
                    // Eliminar la fila de la tabla
                    this.closest('tr').remove();
                } else {
                    alert(result.message || 'Error al eliminar el crédito');
                }
            } catch (error) {
                console.error('Error al eliminar el crédito:', error);
                alert('Ocurrió un error al eliminar el crédito. Por favor, inténtelo de nuevo.');
            }
        }
    });
});
// Edicion y Creacion de credito
document.querySelectorAll('.boton-editar').forEach(boton => {
    boton.addEventListener('click', async function(event) {
        event.preventDefault();
        const id = this.dataset.id;
        
        try {
            const response = await fetch(`/credits/${id}`, {
                method: 'GET'
            });
            
            if (!response.ok) {
                throw new Error('Error en la respuesta del servidor');
            }
            
            const credit = await response.json();
            
            if (!credit.success || !credit.data) {
                alert('Error al obtener el crédito');
                return;
            }
            
            const { cliente, monto, tasa, plazo, fecha } = credit.data;
            
            // Actualizar el modal con los datos del crédito
            const modal = document.getElementById('myModal');
            const modalText = document.getElementById('modal-text');
            const submitButton = document.querySelector('.boton-agregar-model');
            
            modalText.textContent = 'Editar Crédito';
            submitButton.textContent = 'Guardar Cambios';
            
            // Rellenar los campos con verificación
            document.getElementById('cliente').value = cliente || '';
            document.getElementById('monto').value = monto || '';
            document.getElementById('tasa').value = tasa || '';
            document.getElementById('plazo').value = plazo || '';
            document.getElementById('fecha').value = fecha || '';
            
            modal.style.display = 'block';
            const form = modal.querySelector('form');
            form.dataset.action = 'edit';
            form.dataset.id = id;
            
        } catch (error) {
            console.error('Error al obtener el crédito:', error);
            alert('Ocurrió un error al obtener los datos del crédito');
        }
    });
});

// Manejo de la creación y edición
document.querySelector('form').addEventListener('submit', async function(event) {
    event.preventDefault();
    
    // Mostrar estado de carga
    const submitButton = document.querySelector('.boton-agregar-model');
    submitButton.disabled = true;
    
    try {
        const formData = new FormData(event.target);
        const action = this.dataset.action || 'add';
        const id = this.dataset.id;
        
        // Construir la URL según la acción
        const url = action === 'edit' 
            ? `/credits/${id}`
            : '/credits';
            
        // Configurar los headers y método según la acción
        const headers = {
            'Content-Type': 'application/x-www-form-urlencoded'
        };
        
        const response = await fetch(url, {
            method: action === 'edit' ? 'PUT' : 'POST',
            body: new URLSearchParams(formData).toString(),
            headers: headers
        });
        
        const result = await response.json();
        
        if (result.success) {
            // Cerrar el modal y actualizar la tabla
            document.getElementById('myModal').style.display = 'none';
            location.reload();
        } else {
            // Mostrar errores
            const errorMessages = document.querySelectorAll('.error-message');
            errorMessages.forEach(el => el.remove());
            
            Object.entries(result.errors).forEach(([field, message]) => {
                const input = document.getElementById(field);
                if (input) {
                    const errorDiv = document.createElement('div');
                    errorDiv.className = 'error-message';
                    errorDiv.textContent = message;
                    input.closest('.input-container').appendChild(errorDiv);
                }
            });
        }
    } catch (error) {
        console.error('Error al enviar el formulario:', error);
        alert('Ocurrió un error al procesar el formulario. Por favor, inténtelo de nuevo.');
    } finally {
        // Restaurar el botón
        submitButton.disabled = false;
        submitButton.textContent = action === 'edit' ? 'Guardar Cambios' : 'Agregar';
    }
});



// Manejo del modal de charts
document.addEventListener('DOMContentLoaded', function() {
    const modalBtn = document.getElementById('modalBtncharts');
    const modalCharts = document.getElementById('modalCharts');
    const spanClose = document.getElementsByClassName('close-charts')[0];
    
    // Manejar errores si los elementos no existen
    if (!modalBtn || !modalCharts || !spanClose) {
        console.error('Elementos del modal de charts no encontrados');
        return;
    }
    
    // Función para crear las gráficas
    async function crearGraficas() {
        try {
            // Obtener datos de la API
            const response = await fetch('/api/creditos/estadisticas');
            const datos = await response.json();
            
            // Crear gráfica de total de créditos
            const ctxTotal = document.getElementById('graficaTotal').getContext('2d');
            new Chart(ctxTotal, {
                type: 'bar',
                data: {
                    labels: datos.meses,
                    datasets: [{
                        label: 'Total de Créditos',
                        data: datos.totales,
                        backgroundColor: 'rgba(54, 162, 235, 0.2)',
                        borderColor: 'rgba(54, 162, 235, 1)',
                        borderWidth: 1
                    }]
                },
                options: {
                    responsive: true,
                    scales: {
                        y: {
                            beginAtZero: true,
                            title: {
                                display: true,
                                text: 'Cantidad de Créditos'
                            }
                        },
                        x: {
                            title: {
                                display: true,
                                text: 'Meses'
                            }
                        }
                    },
                    plugins: {
                        title: {
                            display: true,
                            text: 'Total de Créditos Otorgados por Mes'
                        }
                    }
                }
            });
            
            // Crear gráfica de distribución por cliente
            const ctxClientes = document.getElementById('graficaClientes').getContext('2d');
            new Chart(ctxClientes, {
                type: 'pie',
                data: {
                    labels: datos.clientes.map(c => c.nombre),
                    datasets: [{
                        data: datos.clientes.map(c => c.total),
                        backgroundColor: datos.clientes.map(() => 
                            `hsl(${Math.random() * 360}, 70%, 60%)`
                        )
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        title: {
                            display: true,
                            text: 'Distribución de Créditos por Cliente'
                        },
                        legend: {
                            position: 'right'
                        }
                    }
                }
            });
            
            // Crear gráfica de distribución por rango de montos
            const ctxMontos = document.getElementById('graficaMontos').getContext('2d');
            new Chart(ctxMontos, {
                type: 'bar',
                data: {
                   labels: datos.rangos.map(r => `${r.min} - ${r.max}`),
                    datasets: [{
                        data: datos.rangos.map(r => r.cantidad),
                        backgroundColor: 'rgba(255, 99, 132, 0.2)',
                        borderColor: 'rgba(255, 99, 132, 1)',
                        borderWidth: 1
                    }]
                },
                options: {
                    responsive: true,
                    scales: {
                        y: {
                            beginAtZero: true,
                            title: {
                                display: true,
                                text: 'Cantidad de Créditos'
                            }
                        },
                        x: {
                            title: {
                                display: true,
                                text: 'Rango de Montos'
                            }
                        }
                    },
                    plugins: {
                        title: {
                            display: true,
                            text: 'Distribución de Créditos por Rango de Montos'
                        }
                    }
                }
            });
            
        } catch (error) {
            console.error('Error al cargar las gráficas:', error);
            alert('Ocurrió un error al cargar los datos de las gráficas');
        }
    }
    
    // Abrir modal
    modalBtn.addEventListener('click', function(e) {
        modalCharts.style.display = 'block';
        crearGraficas();
    });
    
    // Cerrar cuando se hace clic en X
    spanClose.onclick = function() {
        modalCharts.style.display = 'none';
    };
    
    // Cerrar cuando se hace clic fuera
    window.onclick = function(event) {
        if (event.target === modalCharts) {
            modalCharts.style.display = 'none';
        }
    };
});