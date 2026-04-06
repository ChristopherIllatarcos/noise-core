/**
 * NOISE CORE - PORTAL LOGIC (main_login.js)
 * Centraliza alertas terroríficas y navegación por teclado.
 */

document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.querySelector('.login-form-horror') || document.getElementById('registroForm');
    
    // 1. CONFIGURACIÓN BASE DE SWEETALERT (EL ABISMO)
    const swalHorror = Swal.mixin({
        customClass: {
            popup: 'swal-horror-popup',
            title: 'swal-horror-title',
            htmlContainer: 'swal-horror-content',
            confirmButton: 'swal-horror-confirm',
            cancelButton: 'swal-horror-confirm'
        },
        buttonsStyling: false,
        background: '#0a0a0a',
        color: '#eee'
    });

    // 2. SALTO CON ENTER ENTRE INPUTS
    const inputs = document.querySelectorAll('.input-horror');
    inputs.forEach((input, index) => {
        input.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
                e.preventDefault();
                if (index < inputs.length - 1) {
                    inputs[index + 1].focus();
                } else {
                    loginForm.dispatchEvent(new Event('submit'));
                }
            }
        });
    });

    // 3. INTERCEPTAR ENVÍO PARA ALERTAS
    if (loginForm) {
        loginForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            // Si es Registro, pedimos confirmación ritual
            if (loginForm.id === 'registroForm') {
                swalHorror.fire({
                    title: '¡PACTO INICIADO!',
                    text: '¿Confirmas tu entrega total al culto de Noise Core?',
                    icon: 'warning',
                    iconColor: '#ff0000',
                    showCancelButton: true,
                    confirmButtonText: 'SÍ, ACEPTO EL DESTINO',
                    cancelButtonText: 'RETROCEDER'
                }).then((result) => {
                    if (result.isConfirmed) {
                        this.submit();
                    }
                });
            } else {
                // Si es Login, solo mostramos el "Cargando"
                swalHorror.fire({
                    title: 'VERIFICANDO IDENTIDAD...',
                    timer: 1500,
                    timerProgressBar: true,
                    didOpen: () => { Swal.showLoading(); },
                    willClose: () => { this.submit(); }
                });
            }
        });
    }
});

// Función para errores desde Django (se llama desde el HTML)
function mostrarErrorRitual(titulo, mensaje) {
    Swal.fire({
        title: titulo,
        text: mensaje,
        icon: 'error',
        iconColor: '#ff0000',
        customClass: {
            popup: 'swal-horror-popup',
            title: 'swal-horror-title',
            htmlContainer: 'swal-horror-content',
            confirmButton: 'swal-horror-confirm'
        },
        buttonsStyling: false
    });
}

// main.js - El Ojo de Noise Core
document.addEventListener('DOMContentLoaded', () => {
    const icon = document.getElementById('toggleIcon');
    const input = document.getElementById('passInput');
    
    if (icon && input) {
        icon.addEventListener('click', function () {
            // 1. Cambiar el tipo de input (texto/password)
            const isPassword = input.getAttribute('type') === 'password';
            input.setAttribute('type', isPassword ? 'text' : 'password');
            
            // 2. Cambiar la forma del ICONO (Mostrar/Ocultar)
            this.classList.toggle('bx-show');
            this.classList.toggle('bx-hide');
            
            // 3. Cambiar el estilo (color blanco/rojo)
            this.style.color = isPassword ? '#ffffff' : '#ff0000';
            this.style.textShadow = isPassword ? '0 0 10px #ffffff' : 'none';
        });
    }
});