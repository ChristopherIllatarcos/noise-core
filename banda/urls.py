from django.urls import path
from django.contrib import admin
from django.contrib.auth import views as auth_views
from . import views

# --- ESTO ES LO QUE CAMBIA LOS TEXTOS (SIN ROMPER NADA) ---
admin.site.site_header = "NOISE CORE | PORTAL DEL ABISMO"
admin.site.site_title = "Noise Core Admin"
admin.site.index_title = "GESTIÓN DE RITUALES Y PACTOS"

urlpatterns = [
    # --- PÁGINAS PRINCIPALES ---
    path('admin/', admin.site.urls),
    path('', views.home, name='index'),
    path('contacto/', views.contacto, name='contacto'),
    path('musica/', views.musica, name='musica'),
    path('novedades/', views.lista_novedades, name='novedades'),
    path('novedades/<slug:slug>/', views.detalle_novedad, name='detalle_novedad'),
    path('el-abismo/', views.abismo, name='abismo'),
    path('bunker/', views.bunker, name='bunker'),
    path('tour/', views.tour_view, name='tour'),

    # --- AUTENTICACIÓN Y ACCESO (Noise Core Style) ---
    # Usamos la vista de Django con TU template para evitar el cuadro blanco
    path('login-exclusivo/', auth_views.LoginView.as_view(template_name='banda/login.html'), name='login_exclusivo'),
    
    path('registro/', views.registro_view, name='registro'),
    path('activar/<uidb64>/<token>/', views.activar_cuenta, name='activar'),
    path('perfil/', views.perfil_view, name='perfil'),
    
    # Logout unificado (se eliminó la versión duplicada)
    path('logout/', auth_views.LogoutView.as_view(next_page='login_exclusivo'), name='logout'),

    # --- FLUJO DE RECUPERACIÓN DE CLAVE (Sin rastro del Admin) ---
    
    # 1. Formulario para pedir el reset
    path('olvido-clave/', 
         auth_views.PasswordResetView.as_view(template_name='banda/password_reset.html'), 
         name='password_reset'),

    # 2. Confirmación de correo enviado
    path('olvido-clave/enviado/', 
         auth_views.PasswordResetDoneView.as_view(template_name='banda/password_reset_done.html'), 
         name='password_reset_done'),

    # 3. El link que le llega al usuario al correo
    path('reset/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(template_name='banda/password_reset_confirm.html'), 
         name='password_reset_confirm'),

    # 4. Pantalla de éxito final
    path('reset/completado/', 
         auth_views.PasswordResetCompleteView.as_view(template_name='banda/password_reset_complete.html'), 
         name='password_reset_complete'),

    path('olvido-clave/', 
         auth_views.PasswordResetView.as_view(template_name='banda/password_reset.html'), 
         name='password_reset'),

    # 2. LA CLAVE: La página de "Enviado con éxito" (el archivo nuevo que creaste)
    path('olvido-clave/enviado/', 
         auth_views.PasswordResetDoneView.as_view(template_name='banda/password_reset_done.html'), 
         name='password_reset_done'),
     
     path('suscribir/', views.suscribir, name='suscribir'),

    # Cambia tu ruta por esta que acepta el 'tipo'
     path('bunker/agregar/<str:tipo>/<int:producto_id>/', views.agregar_al_carro, name='agregar_al_carro'),

     path('bunker/carro/', views.ver_carro, name='ver_carro'),
     path('bunker/carro/limpiar/', views.limpiar_carro, name='limpiar_carro'),
     path('bunker/checkout/', views.checkout, name='checkout'),
     path('bunker/producto/<int:producto_id>/', views.detalle_producto, name='detalle_producto'),
]