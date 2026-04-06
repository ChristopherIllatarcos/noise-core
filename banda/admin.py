from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Disco, Cancion, Video, Cartelera, VideoDestacado, SliderHome, Novedad, HitoAbismo, Ritual, PerfilUsuario, Suscriptor, Archivo, Disco, ProductoCD, Pedido, Contacto
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from django.utils.html import format_html
# Register your models here.



class CancionInline(admin.TabularInline):
    model = Cancion
    extra = 3 # Te da 3 espacios para canciones de una vez

@admin.register(Disco)
class DiscoAdmin(admin.ModelAdmin):
    # Fusionamos todo aquí:
    list_display = ('titulo', 'subtitulo_inferno', 'orden')
    list_editable = ('orden',)
    search_fields = ('titulo',)
    
    # Mantienes tus canciones (Asegúrate de que CancionInline esté definido arriba)
    inlines = [CancionInline]   

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'subtitulo', 'fecha_creacion')

@admin.register(Cartelera)
class CarteleraAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha_subida')

@admin.register(VideoDestacado)
class VideoDestacadoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'youtube_id', 'activo')
    list_editable = ('activo',)

@admin.register(SliderHome)
class SliderHomeAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'orden', 'activo')
    list_editable = ('orden', 'activo')

@admin.register(Novedad)
class NovedadAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'tag', 'fecha')
    prepopulated_fields = {'slug': ('titulo',)}

@admin.register(HitoAbismo)
class HitoAbismoAdmin(admin.ModelAdmin):
    # Columnas que verás en la lista principal
    list_display = ('mini_evidencia', 'anio', 'titulo', 'orden')
    list_editable = ('orden',)
    list_filter = ('anio',)
    search_fields = ('titulo', 'descripcion')
    
    # Esto es para que la imagen se vea en el listado del admin
    def mini_evidencia(self, obj):
        if obj.imagen:
            return mark_safe(f'<img src="{obj.imagen.url}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 5px; border: 1px solid #ff0000;" />')
        return "Sin evidencia"
    
    mini_evidencia.short_description = "Vista Previa"

    # Para que dentro del formulario de edición también se vea la foto grande
    readonly_fields = ('ver_foto_grande',)

    def ver_foto_grande(self, obj):
        if obj.imagen:
            return mark_safe(f'<img src="{obj.imagen.url}" style="max-width: 300px; border: 2px solid #333;" />')
        return "No hay imagen cargada"

    # Personalizamos el orden del formulario
    fields = ('anio', 'titulo', 'descripcion', 'imagen', 'ver_foto_grande', 'orden')

from .models import Producto

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    # Seguimos con el list_display para editar rápido desde afuera
    list_display = ('nombre', 'precio', 'stock', 'stock_s', 'stock_m', 'stock_l', 'stock_xl', 'stock_xxl')
    
    # Mantenemos el list_editable para que seas el rey de la velocidad en el inventario
    list_editable = ('precio', 'stock', 'stock_s', 'stock_m', 'stock_l', 'stock_xl', 'stock_xxl')
    
    # Organiza el formulario interno con las nuevas medidas
    fieldsets = (
        ('Información General', {
            'fields': ('nombre', 'precio', 'precio_oferta', 'descripcion', 'imagen', 'url_gumroad')
        }),
        ('Estado de Inventario', {
            'fields': ('stock',),
            'description': 'Controla si el producto aparece o no en la tienda.'
        }),
        ('Guía de Tallas y Medidas', {
            'description': 'Configura el stock y las dimensiones (Ancho/Largo) para cada talla.',
            'fields': (
                ('stock_s', 'ancho_s', 'largo_s'),
                ('stock_m', 'ancho_m', 'largo_m'),
                ('stock_l', 'ancho_l', 'largo_l'),
                ('stock_xl', 'ancho_xl', 'largo_xl'),
                ('stock_xxl', 'ancho_xxl', 'largo_xxl'),
            ),
        }),
    )

@admin.register(Ritual)
class RitualAdmin(admin.ModelAdmin):
    list_display = ('fecha', 'ciudad', 'recinto', 'disponible')
    list_filter = ('disponible', 'fecha')
    search_fields = ('ciudad', 'recinto')

# 1. Definimos el "Inline" para que el perfil aparezca dentro del Usuario
class PerfilInline(admin.StackedInline):
    model = PerfilUsuario
    can_delete = False
    verbose_name_plural = 'Información del Culto'

# 2. Extendemos el UserAdmin para ver el estado VIP en la lista principal
class UserAdmin(BaseUserAdmin):
    inlines = (PerfilInline,)
    list_display = ('username', 'email', 'is_staff', 'get_vip') # Añadimos columna VIP

    def get_vip(self, instance):
        return instance.perfil.es_vip
    get_vip.short_description = '¿MIEMBRO DEL CULTO?'
    get_vip.boolean = True # Para que salga el ícono de check verde/rojo

# 3. Limpiamos el registro actual y ponemos el nuevo
admin.site.unregister(User)
admin.site.register(User, UserAdmin)

# --- CONFIGURACIÓN DE TEXTOS ---
admin.site.site_header = "NOISE CORE | PORTAL DEL ABISMO"
admin.site.site_title = "Admin Noise Core"
admin.site.index_title = "GESTIÓN DE RITUALES"

@admin.register(Suscriptor)
class SuscriptorAdmin(admin.ModelAdmin):
    list_display = ('email', 'fecha_union')
    search_fields = ('email',)

@admin.register(Archivo)
class ArchivoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'orden')
    list_editable = ('orden',) # Puedes cambiar el orden rápido desde la lista

@admin.register(ProductoCD)
class ProductoCDAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'precio', 'disponible')
    list_filter = ('disponible',)

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_completo', 'total', 'fecha')
    search_fields = ('nombre_completo', 'rut')

@admin.register(Contacto)
class ContactoAdmin(admin.ModelAdmin):
    # Columnas que se verán en la lista principal
    list_display = ('nombre', 'email', 'whatsapp', 'fecha_envio')
    
    # Filtro lateral por fecha
    list_filter = ('fecha_envio',)
    
    # Buscador por nombre y correo
    search_fields = ('nombre', 'email')
    
    # Hacer que los campos sean de solo lectura (opcional, para no alterar el 'sacrificio')
    readonly_fields = ('nombre', 'email', 'whatsapp', 'mensaje', 'fecha_envio')