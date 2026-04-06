from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# 1. DISCOGRAFÍA (Solo una vez)
class Disco(models.Model):
    titulo = models.CharField(max_length=200) 
    subtitulo_inferno = models.CharField(max_length=200, default="EL INFIERNO TE ESPERA", help_text="Traducción o frase épica arriba")
    portada = models.ImageField(upload_to='discos/')
    fecha_lanzamiento = models.DateField(auto_now_add=True)
    orden = models.IntegerField(default=0)

    class Meta:
        ordering = ['orden']
        verbose_name = "Disco"
        verbose_name_plural = "Discografía"

    def __str__(self):
        return self.titulo

class Cancion(models.Model):
    disco = models.ForeignKey(Disco, related_name='canciones', on_delete=models.CASCADE)   
    numero = models.PositiveIntegerField(help_text="Ej: 1")
    nombre = models.CharField(max_length=200)
    archivo_audio = models.FileField(upload_to='audio/')

    class Meta:
        ordering = ['numero']

    def __str__(self):
        return f"{self.numero} - {self.nombre}"

# 2. VIDEOS Y MULTIMEDIA
class Video(models.Model):
    titulo = models.CharField(max_length=200)
    subtitulo = models.CharField(max_length=200, help_text="Ej: DEMO RITUAL I")
    youtube_id = models.CharField(max_length=50, help_text="Solo el código final del link (ej: KqNBg6ugIzs)")
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha_creacion']

    def __str__(self):
        return self.titulo

class VideoDestacado(models.Model):
    titulo = models.CharField(max_length=200, default="EL RITUAL EN VIVO")
    youtube_id = models.CharField(max_length=50, help_text="Pega solo el ID del video (ej: 3WgaOBc_LbM)")
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Video Destacado"
        verbose_name_plural = "Video Destacado (Portada)"

    def __str__(self):
        return self.titulo

# 3. PORTADA Y SLIDERS
class Cartelera(models.Model):
    titulo = models.CharField(max_length=100, blank=True, help_text="Opcional: nombre del evento o foto")
    imagen = models.ImageField(upload_to='cartelera/')
    fecha_subida = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Cartelera"
        ordering = ['-fecha_subida']

    def __str__(self):
        return self.titulo if self.titulo else f"Imagen {self.id}"

class SliderHome(models.Model):
    titulo = models.CharField(max_length=100, blank=True)
    imagen = models.ImageField(upload_to='slider/')
    orden = models.IntegerField(default=0)
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Foto Slider Principal"
        verbose_name_plural = "Slider Principal (Portada)"
        ordering = ['orden']

    def __str__(self):
        return self.titulo or f"Foto {self.id}"

# 4. CONTENIDO Y TIENDA
class Novedad(models.Model):
    TAG_CHOICES = [
        ('EQUIPAMIENTO', 'Equipamiento'),
        ('CRÓNICA', 'Crónica'),
        ('BACKSTAGE', 'Backstage'),
        ('LANZAMIENTO', 'Lanzamiento'),
    ]
    titulo = models.CharField(max_length=200)
    subtitulo = models.CharField(max_length=250, blank=True)
    slug = models.SlugField(unique=True)
    contenido = models.TextField()
    imagen = models.ImageField(upload_to='novedades/')
    tag = models.CharField(max_length=20, choices=TAG_CHOICES, default='CRÓNICA')
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.IntegerField()
    # Mantenemos tu precio de oferta
    precio_oferta = models.IntegerField(blank=True, null=True, verbose_name="Precio Oferta (Opcional)") 
    descripcion = models.TextField(blank=True)
    imagen = models.ImageField(upload_to='bunker/')
    url_gumroad = models.URLField(blank=True)
    
    # CONTROL DE STOCK GENERAL
    stock = models.BooleanField(default=True, verbose_name="¿Visible en tienda?")
    
    # --- TALLA S ---
    stock_s = models.BooleanField(default=True, verbose_name="Stock Talla S")
    ancho_s = models.CharField(max_length=10, default="48 cm", verbose_name="Ancho S")
    largo_s = models.CharField(max_length=10, default="68 cm", verbose_name="Largo S")

    # --- TALLA M ---
    stock_m = models.BooleanField(default=True, verbose_name="Stock Talla M")
    ancho_m = models.CharField(max_length=10, default="51 cm", verbose_name="Ancho M")
    largo_m = models.CharField(max_length=10, default="71 cm", verbose_name="Largo M")

    # --- TALLA L ---
    stock_l = models.BooleanField(default=True, verbose_name="Stock Talla L")
    ancho_l = models.CharField(max_length=10, default="54 cm", verbose_name="Ancho L")
    largo_l = models.CharField(max_length=10, default="73 cm", verbose_name="Largo L")

    # --- TALLA XL ---
    stock_xl = models.BooleanField(default=True, verbose_name="Stock Talla XL")
    ancho_xl = models.CharField(max_length=10, default="57 cm", verbose_name="Ancho XL")
    largo_xl = models.CharField(max_length=10, default="76 cm", verbose_name="Largo XL")

    # --- TALLA XXL ---
    stock_xxl = models.BooleanField(default=True, verbose_name="Stock Talla XXL")
    ancho_xxl = models.CharField(max_length=10, default="60 cm", verbose_name="Ancho XXL")
    largo_xxl = models.CharField(max_length=10, default="79 cm", verbose_name="Largo XXL")

    def __str__(self):
        return self.nombre
    

# 5. HISTORIA Y EVENTOS
class HitoAbismo(models.Model):
    anio = models.IntegerField(verbose_name="Año")
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='abismo/', blank=True, null=True)
    orden = models.IntegerField(default=0)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-anio', 'orden']

    def __str__(self):
        return f"{self.anio} - {self.titulo}"

class Ritual(models.Model):
    fecha = models.DateTimeField()
    ciudad = models.CharField(max_length=100)
    recinto = models.CharField(max_length=200)
    link_entradas = models.URLField(max_length=500, blank=True, null=True)
    disponible = models.BooleanField(default=True)
    creado_el = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['fecha']

    def __str__(self):
        return f"{self.fecha.strftime('%d/%m/%Y')} - {self.ciudad}"

# 6. USUARIOS Y PERFILES
class PerfilUsuario(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    es_vip = models.BooleanField(default=False)
    bio = models.TextField(max_length=500, blank=True)
    avatar = models.ImageField(upload_to='perfiles/', null=True, blank=True)
    fecha_union = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Perfil de {self.usuario.username}"

@receiver(post_save, sender=User)
def manejar_perfil_usuario(sender, instance, created, **kwargs):
    if created:
        PerfilUsuario.objects.get_or_create(usuario=instance)

class Suscriptor(models.Model):
    email = models.EmailField(unique=True)
    fecha_union = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Suscriptores del Culto"

    def __str__(self):
        return self.email

# 7. ARCHIVO NOISECORE (Galería)
class Archivo(models.Model):
    CATEGORIAS = [
        ('DISCOGRAFIA', 'Discografía'),
        ('TOKATAS', 'Tokatas Históricas'),
        ('MERCH', 'Merchandising'),
        ('MANUSCRITOS', 'Manuscriptos'),
    ]
    titulo = models.CharField(max_length=100)
    categoria = models.CharField(max_length=50, choices=CATEGORIAS)
    imagen = models.ImageField(upload_to='archivos_noisecore/')
    orden = models.IntegerField(default=0)

    class Meta:
        ordering = ['orden']

    def __str__(self):
        return f"{self.titulo} - {self.categoria}"
    
class ProductoCD(models.Model):
    titulo = models.CharField(max_length=200)
    imagen = models.ImageField(upload_to='bunker/cds/')
    precio = models.IntegerField()
    descripcion_corta = models.CharField(max_length=255, default="Edición Jewel Case / Limitada")
    url_compra = models.URLField(max_length=500, blank=True, help_text="Link a Gumroad o Carrito")
    disponible = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"CD: {self.titulo}"

# En banda/models.py

class Pedido(models.Model):
    nombre_completo = models.CharField(max_length=100)
    rut = models.CharField(max_length=12)
    email = models.EmailField()
    telefono = models.CharField(max_length=15)
    direccion = models.CharField(max_length=255)
    comuna = models.CharField(max_length=100)  
    region = models.CharField(max_length=100)
    talla = models.CharField(max_length=50, blank=True, null=True, help_text="Talla de polera/polerón")
    total = models.IntegerField()
    detalle = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido #{self.id} - {self.nombre_completo}"
    
class Contacto(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Tu Nombre o Tu Alma")
    email = models.EmailField(verbose_name="Correo Infernal")
    whatsapp = models.CharField(max_length=20, null=True, blank=True)
    mensaje = models.TextField(verbose_name="Mensaje de Sacrificio")
    fecha_envio = models.DateTimeField(auto_now_add=True, verbose_name="Fecha del Ritual")

    def __str__(self):
        return f"{self.nombre} - {self.email}"

    class Meta:
        verbose_name = "Contacto"
        verbose_name_plural = "Contactos del Abismo"

