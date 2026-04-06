document.addEventListener('DOMContentLoaded', function() {
    console.log("Bienvenido al abismo... Noise Core cargado.");

    // 1. EFECTO DEL TÍTULO (PROTEGIDO)
    const title = document.querySelector('.glitch-title');
    
    if (title) {
        document.addEventListener('mousemove', function(e) {
            const x = (window.innerWidth / 2 - e.pageX) / 30;
            const y = (window.innerHeight / 2 - e.pageY) / 30;
            title.style.transform = "rotateY(" + x + "deg) rotateX(" + y + "deg)";
        });
    }

    // 2. LÓGICA DEL SLIDER
    const slides = document.querySelectorAll('.slide-item');
    let currentSlide = 0;
    const slideInterval = 5000;

    function nextSlide() {
        if (slides.length > 0) {
            // Quitamos active de la actual
            slides[currentSlide].classList.remove('active');
            // Calculamos la siguiente
            currentSlide = (currentSlide + 1) % slides.length;
            // Ponemos active a la nueva
            slides[currentSlide].classList.add('active');
        }
    }

    // Solo corre si hay más de una foto
    if (slides.length > 1) {
        setInterval(nextSlide, slideInterval);
    }
});

/* --- RITUAL DE CARGA: BARRA ROJO BRILLANTE --- */
window.addEventListener('load', () => {
    const preloader = document.getElementById('preloader-ritual');
    const barra = document.getElementById('barra-progreso');

    if (barra) {
        // 1. Al terminar la carga, la mandamos al 100%
        barra.style.width = '100%';

        // 2. Esperamos el brillo final y desvanecemos
        setTimeout(() => {
            if (preloader) {
                preloader.style.opacity = '0';
                preloader.style.transition = 'opacity 0.6s ease';
                
                // 3. Lo quitamos para que no moleste al menú
                setTimeout(() => {
                    preloader.style.display = 'none';
                }, 600);
            }
        }, 400);
    }
});

// Opcional: Un pequeño empujón apenas abre la página
document.addEventListener("DOMContentLoaded", () => {
    const barra = document.getElementById('barra-progreso');
    if (barra) {
        barra.style.width = '30%'; // Empieza el ritual apenas lee el HTML
    }
});


/* --- BOTÓN VOLVER AL ABISMO (BACK TO TOP) --- */
document.addEventListener('DOMContentLoaded', () => {
    const btnSubir = document.getElementById('btn-subir-abismo');
    
    if (btnSubir) {
        // 1. Detectamos el scroll para mostrar/ocultar el botón
        window.addEventListener('scroll', () => {
            if (window.scrollY > 500) { // Aparece después de 500px de scroll
                btnSubir.classList.remove('oculto');
                btnSubir.classList.add('visible');
            } else {
                btnSubir.classList.remove('visible');
                btnSubir.classList.add('oculto');
            }
        });

        // 2. Al hacer clic, subimos al inicio con suavidad
        btnSubir.addEventListener('click', () => {
            window.scrollTo({
                top: 0,
                behavior: 'smooth' // Efecto de scroll suave
            });
        });
    }
});

/* --- LÓGICA DEL PANEL DE LOGIN (CALAVERA) --- */
document.addEventListener('DOMContentLoaded', () => {
    const loginTrigger = document.getElementById('loginTrigger');
    const loginPanel = document.getElementById('loginPanel');

    if (loginTrigger && loginPanel) {
        // Al hacer click en la calavera
        loginTrigger.addEventListener('click', (e) => {
            e.preventDefault();
            loginPanel.classList.toggle('show');
        });

        // Cerrar el panel si haces click en cualquier otra parte de la pantalla
        document.addEventListener('click', (e) => {
            if (!loginPanel.contains(e.target) && !loginTrigger.contains(e.target)) {
                loginPanel.classList.remove('show');
            }
        });
    }
});

// Esperamos a que el DOM esté listo
document.addEventListener('DOMContentLoaded', function() {
    
    const btnLogout = document.getElementById('btn-cerrar-pacto');

    if (btnLogout) {
        btnLogout.addEventListener('click', function(event) {
            event.preventDefault(); // Evitamos que cierre sesión de inmediato
            const logoutUrl = this.getAttribute('href');

            Swal.fire({
                title: '¿ROMPIENDO EL PACTO?',
                text: "Si abandonas el ritual, las sombras se desvanecerán...",
                icon: 'warning',
                showCancelButton: true,
                confirmButtonColor: '#8b0000', // Rojo Sangre
                cancelButtonColor: '#1a1a1a', // Negro Metal
                confirmButtonText: 'SÍ, ABANDONAR',
                cancelButtonText: 'QUEDARME EN EL CAOS',
                background: '#000',
                color: '#ff0000',
                // Un fondo de pantalla con efecto de fuego o humo (opcional)
                backdrop: `rgba(0,0,0,0.8)` 
            }).then((result) => {
                if (result.isConfirmed) {
                    // Si el usuario confirma, lo enviamos a la URL de logout de Django
                    window.location.href = logoutUrl;
                }
            });
        });
    }
});

// static/js/main.js

function confirmarCierreSesion(event) {
    event.preventDefault(); // Detenemos el cierre inmediato

    Swal.fire({
        title: '¿ABANDONAS EL ABISMO?',
        text: "Las sombras te extrañarán, mortal...",
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#8b0000', // Rojo Sangre
        cancelButtonColor: '#1a1a1a', // Negro Metal
        confirmButtonText: 'SÍ, CERRAR PACTO',
        cancelButtonText: 'QUEDARME EN EL CAOS',
        background: '#000',
        color: '#ff0000',
        backdrop: `rgba(0,0,0,0.9)`
    }).then((result) => {
        if (result.isConfirmed) {
            // Si el usuario confirma, disparamos el formulario oculto
            document.getElementById('logout-form').submit();
        }
    });
}

// main.js - Efecto Eléctrico Noise Core
document.addEventListener('DOMContentLoaded', () => {
    const container = document.getElementById('canvas-container');
    const logo = document.getElementById('logo-noise');
    
    if (!container || !logo) return;

    let canvas = document.createElement('canvas');
    let ctx = canvas.getContext('2d');
    let animationId;
    let isHovering = false;

    // Configuración del canvas
    container.style.position = 'relative';
    canvas.style.position = 'absolute';
    canvas.style.top = '-50px'; 
    canvas.style.left = '-50px';
    canvas.style.pointerEvents = 'none';
    canvas.style.zIndex = '1';
    container.appendChild(canvas);

    function resizeCanvas() {
        canvas.width = container.offsetWidth + 100;
        canvas.height = container.offsetHeight + 100;
    }

    window.addEventListener('resize', resizeCanvas);
    resizeCanvas();

    function drawLightning(x1, y1, x2, y2, segments) {
        ctx.strokeStyle = '#ff0000'; // Rojo Eléctrico
        ctx.lineWidth = 2;
        ctx.shadowBlur = 15;
        ctx.shadowColor = '#ff0000';
        
        ctx.beginPath();
        ctx.moveTo(x1, y1);
        
        for (let i = 0; i < segments; i++) {
            // Movimiento errático del rayo
            x1 += (x2 - x1) / segments + (Math.random() - 0.5) * 30;
            y1 += (y2 - y1) / segments + (Math.random() - 0.5) * 30;
            ctx.lineTo(x1, y1);
        }
        ctx.stroke();
    }

    function animate() {
        if (!isHovering) {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            return;
        }
        
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        
        // Dibujar 2 o 3 rayos que salen del logo
        for (let i = 0; i < 3; i++) {
            const startX = Math.random() * canvas.width;
            const startY = Math.random() * canvas.height;
            // Rayos cortos y rápidos
            drawLightning(startX, startY, startX + (Math.random()-0.5)*80, startY + (Math.random()-0.5)*80, 5);
        }
        
        // Velocidad de los chispazos (60ms para que sea frenético)
        setTimeout(() => {
            animationId = requestAnimationFrame(animate);
        }, 60);
    }

    container.addEventListener('mouseenter', () => {
        isHovering = true;
        animate();
    });

    container.addEventListener('mouseleave', () => {
        isHovering = false;
        cancelAnimationFrame(animationId);
        ctx.clearRect(0, 0, canvas.width, canvas.height);
    });
});

document.addEventListener('DOMContentLoaded', () => {
    const container = document.getElementById('canvas-container');
    const logo = document.getElementById('logo-noise');
    
    if (!container || !logo) return;

    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    container.appendChild(canvas);

    // Estilo del canvas para que esté ENCIMA y sea gigante
    canvas.style.position = 'absolute';
    canvas.style.top = '50%';
    canvas.style.left = '50%';
    canvas.style.transform = 'translate(-50%, -50%)';
    canvas.style.pointerEvents = 'none';
    canvas.style.zIndex = '999'; // Supervivencia total, encima de todo

    function resize() {
        canvas.width = container.offsetWidth + 200;
        canvas.height = container.offsetHeight + 200;
    }
    window.addEventListener('resize', resize);
    resize();

    function createLightning() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        
        // Dibujamos 3 rayos aleatorios
        for (let i = 0; i < 3; i++) {
            let x = canvas.width / 2 + (Math.random() - 0.5) * 100;
            let y = canvas.height / 2 + (Math.random() - 0.5) * 100;
            
            ctx.beginPath();
            ctx.strokeStyle = '#ff0000';
            ctx.lineWidth = 2;
            ctx.shadowBlur = 15;
            ctx.shadowColor = '#ff0000';
            ctx.moveTo(x, y);

            // El rayo "salta" 5 veces
            for (let j = 0; j < 5; j++) {
                x += (Math.random() - 0.5) * 100;
                y += (Math.random() - 0.5) * 100;
                ctx.lineTo(x, y);
            }
            ctx.stroke();
        }
    }

    let interval;
    container.addEventListener('mouseenter', () => {
        // Ejecuta la función de rayos cada 80ms (frenético)
        interval = setInterval(createLightning, 80);
    });

    container.addEventListener('mouseleave', () => {
        clearInterval(interval);
        ctx.clearRect(0, 0, canvas.width, canvas.height);
    });
});

/* Configuración del Carrusel 3D - Estilo Archivos Slaytanic */

document.addEventListener('DOMContentLoaded', function() {
    
    const swiperContainer = document.querySelector('.swiper-archivos');
    
    if (swiperContainer) {
        const swiper = new Swiper(".swiper-archivos", {
            // 1. EFECTO Y VISUALIZACIÓN
            effect: "coverflow",
            grabCursor: true,
            centeredSlides: true,
            slidesPerView: "auto", 
            initialSlide: 2, // Arranca en una posición media para evitar trabas iniciales

            // 2. EL BUCLE (Aquí suele estar el fallo)
            loop: true,
            loopedSlides: 4, // Obliga a Swiper a crear copias suficientes
            
            // 3. VELOCIDAD Y MOVIMIENTO
            speed: 1000, 
            autoplay: {
                delay: 2000,
                disableOnInteraction: false,
                pauseOnMouseEnter: false,
            },

            // 4. ESTO DESPIERTA AL SWIPER SI SE QUEDA PEGADO
            observer: true,
            observeParents: true,
            watchSlidesProgress: true,
            watchOverflow: true,

            // 5. AJUSTES 3D (Bajamos un poco el stretch para evitar colisiones)
            coverflowEffect: {
                rotate: 30,      
                stretch: 10,      
                depth: 200,      
                modifier: 1,     
                slideShadows: true, 
            },

            // 6. NAVEGACIÓN
            navigation: {
                nextEl: ".swiper-button-next",
                prevEl: ".swiper-button-prev",
            },
        });

        // Forzar actualización manual después de 500ms por si el DOM tardó
        setTimeout(() => {
            swiper.update();
            swiper.autoplay.start();
        }, 500);
    }
});