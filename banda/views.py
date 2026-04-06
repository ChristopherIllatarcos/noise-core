from django.shortcuts import render,get_object_or_404, render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .models import Disco, Video, Cartelera, VideoDestacado, SliderHome, Novedad, HitoAbismo, Producto, Ritual, Suscriptor, Archivo, ProductoCD, Contacto
from django.utils import timezone
from django.contrib.auth.decorators import login_required

from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import EmailMessage, send_mail, EmailMultiAlternatives
from .forms import RegistroForm
from django.conf import settings
from django.utils.html import strip_tags
from .forms import CheckoutForm




def home(request):
    # 1. --- LÓGICA DE INICIO DE SESIÓN (EL CRÁNEO) ---
    if request.method == 'POST' and 'username' in request.POST:
        user_id = request.POST.get('username')
        clave = request.POST.get('password')
        
        user = authenticate(request, username=user_id, password=clave)
        
        if user is not None:
            login(request, user)
            return redirect('perfil') 
        else:
            messages.error(request, "IDENTIDAD RECHAZADA")
            return redirect('index')

    # 2. --- DATOS DINÁMICOS ---
    archivos = Archivo.objects.all() # <--- ¡Aquí los traes del abismo!
    fotos_cartelera = Cartelera.objects.all()
    ritual_vivo = VideoDestacado.objects.filter(activo=True).last()
    fotos_slider = SliderHome.objects.filter(activo=True)
    
    # 3. --- CONTADORES DEL ABISMO ---
    total_fieles = Suscriptor.objects.count()
    total_rituales = fotos_cartelera.count() 

    # 4. --- RENDER FINAL ---
    # ¡IMPORTANTE! Agregué 'archivos': archivos al diccionario abajo
    return render(request, 'banda/index.html', {
        'archivos': archivos, # <--- ESTO ES LO QUE FALTABA
        'fotos_cartelera': fotos_cartelera,
        'ritual_vivo': ritual_vivo,
        'fotos_slider': fotos_slider,
        'total_culto': total_fieles, 
        'total_rituales': total_rituales,
    })
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from .models import Contacto # Tu modelo de la base de datos

def contacto(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        email = request.POST.get('email')
        whatsapp = request.POST.get('whatsapp', '')
        mensaje = request.POST.get('mensaje')

        # Guardar en base de datos
        Contacto.objects.create(
            nombre=nombre, email=email, whatsapp=whatsapp, mensaje=mensaje
        )

        # Enviar correo
        try:
            send_mail(
                f"NUEVO SACRIFICIO: {nombre}",
                f"Nombre: {nombre}\nEmail: {email}\nWhatsApp: {whatsapp}\n\nMensaje:\n{mensaje}",
                'noisecoreoficial@gmail.com',
                ['noisecoreoficial@gmail.com'],
                fail_silently=False,
            )
        except:
            pass # Si el mail falla, igual queremos que el fan vea el éxito en web

        # Mandamos el mensaje de éxito para SweetAlert
        messages.success(request, '¡Recibido!')
        return redirect('contacto') # Redirige a la misma página

    return render(request, 'banda/contacto.html')

def musica(request):
    return render(request, 'banda/musica.html')


def musica(request):
    discos = Disco.objects.prefetch_related('canciones').all().order_by('-fecha_lanzamiento')
    return render(request, 'banda/musica.html', {'discos': discos})

def musica(request):
    discos = Disco.objects.prefetch_related('canciones').all().order_by('-fecha_lanzamiento')
    videos = Video.objects.all() # Traemos todos los videos
    return render(request, 'banda/musica.html', {
        'discos': discos,
        'videos': videos
    })

def lista_novedades(request):
    novedades = Novedad.objects.all().order_by('-fecha') # Las más nuevas primero
    return render(request, 'banda/novedades.html', {'novedades': novedades})

def detalle_novedad(request, slug):
    noticia = get_object_or_404(Novedad, slug=slug) # Todo junto aquí
    return render(request, 'banda/detalle_novedad.html', {'noticia': noticia})

def el_abismo(request):
    return render(request, 'banda/abismo.html')

def abismo(request):
    hitos = HitoAbismo.objects.all()
    return render(request, 'banda/abismo.html', {'hitos': hitos})

def bunker(request):
    productos = Producto.objects.all()
    return render(request, 'banda/bunker.html', {'productos': productos})

def tour_view(request):
    rituales = Ritual.objects.filter(fecha__gte=timezone.now()).order_by('fecha')
    
    return render(request, 'banda/tour.html', {
        'fechas': rituales
    })

# Vista para el perfil o área privada
@login_required
def perfil_view(request):
    return render(request, 'banda/perfil.html')

# Ajuste en tu index_view para que sepa si hubo error de login
def index_view(request):
    # Si el login falla, Django redirige al login con errores
    return render(request, 'banda/index.html')

def login_page(request):
    if request.method == 'POST':
        user_id = request.POST.get('username')
        clave = request.POST.get('password')
        
        # Importante: verifica que authenticate esté importado
        user = authenticate(request, username=user_id, password=clave)
        
        if user is not None:
            if user.is_active:
                login(request, user)
                return redirect('perfil') # O 'abismo'
            else:
                messages.error(request, "TU ALMA AÚN NO HA SIDO ACTIVADA. REVISA TU CORREO.")
                return render(request, 'banda/login.html')
        else:
            messages.error(request, "IDENTIDAD RECHAZADA O CLAVE INVÁLIDA.")
            # USAMOS RENDER, NO REDIRECT, PARA MOSTRAR EL ERROR
            return render(request, 'banda/login.html')

    return render(request, 'banda/login.html')

def registro_view(request):
    if request.method == 'POST':
        nombre = request.POST.get('username')
        email = request.POST.get('email')
        clave = request.POST.get('password')
        clave_conf = request.POST.get('password_confirm')

        # 1. Validaciones de Ritual
        if clave != clave_conf:
            messages.error(request, "LAS LLAVES NO COINCIDEN.")
            return render(request, 'banda/registro.html')

        if User.objects.filter(username=nombre).exists():
            messages.error(request, "ESA IDENTIDAD YA EXISTE EN EL ABISMO.")
            return render(request, 'banda/registro.html')

        # 2. Crear Usuario DESACTIVADO (is_active=False)
        # Esto impide que entren antes de confirmar el correo
        user = User.objects.create_user(username=nombre, email=email, password=clave)
        user.is_active = False 
        user.save()

        # 3. Preparar el envío del correo
        current_site = get_current_site(request)
        mail_subject = 'ACTIVA TU ALMA EN NOISE CORE'
        
        # Generamos el mensaje usando el template que crearemos
        message = render_to_string('banda/email_confirmacion.html', {
            'user': user,
            'domain': current_site.domain,
            'uid': urlsafe_base64_encode(force_bytes(user.pk)),
            'token': default_token_generator.make_token(user),
        })
        
        # 4. Enviar el mensaje al iniciado
        try:
            email_obj = EmailMessage(mail_subject, message, to=[email])
            email_obj.send()
            # Mostramos una página de éxito temporal
            return render(request, 'banda/confirmacion_enviada.html', {'email': email})
        except Exception as e:
            # Si falla el envío (por configuración de Gmail), borramos al user para que pueda reintentar
            user.delete()
            messages.error(request, "EL MENSAJERO DEL ABISMO FALLÓ. REVISA TU CONFIGURACIÓN.")
            return render(request, 'banda/registro.html')

    return render(request, 'banda/registro.html')

def activar_cuenta(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        return render(request, 'banda/activacion_exitosa.html')
    else:
        return render(request, 'banda/activacion_fallida.html')
    

def registro_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            # 1. Creamos al usuario
            user = form.save()
            
            # 2. Intentamos el envío de correo
            try:
                mail_subject = 'BIENVENIDO AL ABISMO | NOISE CORE'
                # El template que creamos: banda/email_confirmacion.html
                html_message = render_to_string('banda/email_confirmacion.html', {
                    'user': user,
                })
                
                email = EmailMessage(
                    mail_subject,
                    html_message,
                    'noisecoreoficial@gmail.com', # Tu correo de settings
                    [user.email]                   # El correo que el usuario anotó
                )
                email.content_subtype = "html" # Importante para el diseño
                email.send(fail_silently=False)
                
                # Preparamos el mensaje para SweetAlert2
                messages.success(request, f"¡Pacto Forjado, {user.username}! Revisa tu correo.")
                
            except Exception as e:
                # Si Gmail falla, imprimimos el error en la terminal negra
                print(f"--- ERROR EN EL RITUAL DE CORREO: {e} ---")
                messages.warning(request, "Pacto forjado, pero el cuervo no pudo entregar el mensaje.")

            # 3. Logueamos al usuario y redirigimos
            login(request, user)
            return redirect('index') 
        else:
            # Si el formulario no es válido (ej: claves distintas)
            messages.error(request, "Error en el ritual: Datos inválidos.")
            
    return render(request, 'banda/registro.html')

def suscribir(request):
    if request.method == 'POST':
        email = request.POST.get('email_culto')
        
        if Suscriptor.objects.filter(email=email).exists():
            messages.warning(request, "Tu alma ya pertenece al culto.")
        else:
            Suscriptor.objects.create(email=email)
            
            # --- LÓGICA DEL CORREO CON ESTILO ---
            subject = 'BIENVENIDO AL ABISMO - NOISECORE'
            # Renderizamos el HTML con la variable del email
            html_message = render_to_string('banda/email_bienvenida.html', {'email': email})
            # Versión en texto plano (por si el correo del usuario no soporta HTML)
            plain_message = strip_tags(html_message) 
            
            try:
                send_mail(
                    subject,
                    plain_message,
                    f"NOISECORE <{settings.EMAIL_HOST_USER}>", # Esto pone el nombre de la banda en la bandeja de entrada
                    [email],
                    html_message=html_message, # <--- AQUÍ VA EL DISEÑO
                    fail_silently=False,
                )
                messages.success(request, "¡Bienvenido al abismo! Revisa tu bandeja.")
            except Exception as e:
                messages.error(request, f"Guardado, pero el cuervo falló: {e}")
            
    return redirect('index')

def bunker(request):  # <--- Ahora coincide con el path del urls.py
    productos_merch = Producto.objects.all()
    productos_cds = ProductoCD.objects.all() # Traemos todos para probar
    
    print(f"DEBUG: CDs encontrados: {productos_cds.count()}") # Esto TIENE que salir ahora
    
    context = {
        'productos': productos_merch,
        'cds': productos_cds,
    }                                                                                                                       
    return render(request, 'banda/bunker.html', context)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    

def agregar_al_carro(request, tipo, producto_id):
    # 1. Elegimos el modelo según el tipo que viene de la URL
    if tipo == 'cd':
        obj = get_object_or_404(ProductoCD, id=producto_id)
        nombre_prod = obj.titulo  # Los CDs suelen tener 'titulo'
    else:
        obj = get_object_or_404(Producto, id=producto_id)
        nombre_prod = obj.nombre  # La Merch suele tener 'nombre'

    # 2. Inicializamos el carrito
    carrito = request.session.get('carrito', {})
    
    # Creamos una llave única combinando tipo e ID (ej: "cd_5" o "merch_2")
    # Esto evita que un CD y una Polera con el mismo ID se choquen
    llave = f"{tipo}_{producto_id}"

    # 3. Agregamos o sumamos
    if llave in carrito:
        carrito[llave]['cantidad'] += 1
    else:
        carrito[llave] = {
            'id': obj.id,
            'tipo': tipo,
            'titulo': nombre_prod,
            'precio': int(obj.precio),
            'cantidad': 1,
            'imagen': obj.imagen.url if obj.imagen else ""
        }

    # 4. Guardamos
    request.session['carrito'] = carrito
    request.session.modified = True
    
    return redirect('bunker')

def ver_carro(request):
    # Traemos el carrito de la sesión, si no existe, mandamos un dict vacío
    carrito = request.session.get('carrito', {})
    
    context = {
        'carrito': carrito,
    }
    return render(request, 'banda/carro_detalle.html', context)

def limpiar_carro(request):
    # Función rápida por si el usuario quiere vaciar todo
    request.session['carrito'] = {}
    request.session.modified = True
    return redirect('ver_carro')






def checkout(request):
    carrito = request.session.get('carrito', {})
    if not carrito:
        return redirect('bunker')

    # --- LÓGICA INTELIGENTE: ¿HAY POLERAS? ---
    hay_merch = False
    for item in carrito.values():
        # Verificamos si el item es de tipo 'merch' o tiene tallas
        if item.get('tipo') == 'merch': 
            hay_merch = True
            break
    # -----------------------------------------

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # 1. GUARDAR EN LA BASE DE DATOS
            pedido = form.save(commit=False)
            
            # Capturamos la talla del POST (si no existe, ponemos N/A)
            talla_elegida = request.POST.get('talla', 'N/A')
            
            total = sum(int(item['precio']) * item['cantidad'] for item in carrito.values())
            
            detalle_productos = ""
            for item in carrito.values():
                detalle_productos += f"{item['titulo']} x{item['cantidad']} (${item['precio']}), "
            
            pedido.total = total
            pedido.detalle = detalle_productos
            pedido.talla = talla_elegida # Guardamos la talla en el modelo del pedido
            pedido.save() 

            # 2. DATOS DE TRANSFERENCIA (Se mantienen igual)
            correo_contacto = "noisecoreoficial@gmail.com"
            url_logo = "https://i.imgur.com/muh01aD.png"

            # 3. CORREO PARA EL CLIENTE (Se mantiene igual, puedes usar pedido.talla si quieres mostrarla)
            # ... (tu código de html_cliente y msg_cliente.send()) ...

            # 4. CORREO PARA LA BANDA (Actualizado con la talla real)
            asunto_banda = f"🔥 NUEVA VENTA: {pedido.nombre_completo}"
            cuerpo_banda = f"""
            NUEVA VENTA EN EL BÚNKER (Pedido #{pedido.id})
            -----------------------
            Cliente: {pedido.nombre_completo}
            RUT: {pedido.rut}
            Teléfono: {pedido.telefono}
            TALLA ELEGIDA: {talla_elegida}  <-- ACTUALIZADO
            Dirección: {pedido.direccion}, {pedido.comuna}
            
            PRODUCTOS:
            {detalle_productos}
            
            TOTAL: ${total} 
            """
            send_mail(asunto_banda, cuerpo_banda, correo_contacto, [correo_contacto])

            # 5. VACIAR Y FINALIZAR
            request.session['carrito'] = {}
            return render(request, 'banda/pedido_exitoso.html')
            
    else:
        form = CheckoutForm()

    # IMPORTANTE: Pasamos 'hay_merch' al context para que el HTML sepa si mostrar el selector
    return render(request, 'banda/checkout.html', {
        'form': form, 
        'carrito': carrito, 
        'hay_merch': hay_merch
    })

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    return render(request, 'banda/detalle_producto.html', {'producto': producto})