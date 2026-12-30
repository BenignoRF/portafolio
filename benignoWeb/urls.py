"""
URL configuration for benignoWeb project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from benignoWeb.views import home
from django.views.generic import TemplateView

urlpatterns = [
    path('', home, name='home'),
    path('post-ciberseguridad-emprendedores-nist.html', TemplateView.as_view(template_name='post-ciberseguridad-emprendedores-nist.html'), name='post_ciberseguridad_emprendedores'),
    path('post-wordpress-seguridad-mantenimiento.html', TemplateView.as_view(template_name='post-wordpress-seguridad-mantenimiento.html'), name='post_wordpress_seguridad_mantenimiento'),
    path('post-gemini-tareas-conectadas.html', TemplateView.as_view(template_name='post-gemini-tareas-conectadas.html'), name='post_gemini_tareas_conectadas'),
    path('post-wordpress-reprint-copia-pruebas.html', TemplateView.as_view(template_name='post-wordpress-reprint-copia-pruebas.html'), name='post_wordpress_reprint'),
    path('post-agentes-windows-automatizacion.html', TemplateView.as_view(template_name='post-agentes-windows-automatizacion.html'), name='post_agentes_windows'),
    path('post-github-copilot-supervision.html', TemplateView.as_view(template_name='post-github-copilot-supervision.html'), name='post_github_copilot_supervision'),
    path('post-copias-seguridad-recuperacion.html', TemplateView.as_view(template_name='post-copias-seguridad-recuperacion.html'), name='post_copias_recuperacion'),
    path('post-formularios-accesibles.html', TemplateView.as_view(template_name='post-formularios-accesibles.html'), name='post_formularios_accesibles'),
    path('post-imagenes-web-carga.html', TemplateView.as_view(template_name='post-imagenes-web-carga.html'), name='post_imagenes_web_carga'),
    path('post-importar-csv-sin-duplicados.html', TemplateView.as_view(template_name='post-importar-csv-sin-duplicados.html'), name='post_importar_csv'),
    path('posts.html', TemplateView.as_view(template_name='posts.html'), name='posts'),
    path('post-automatizar-primera-tarea.html', TemplateView.as_view(template_name='post-automatizar-primera-tarea.html'), name='post_automatizar_primera_tarea'),
    path('post-pedidos-whatsapp.html', TemplateView.as_view(template_name='post-pedidos-whatsapp.html'), name='post_pedidos_whatsapp'),
    path('post-gemini-pequenos-negocios.html', TemplateView.as_view(template_name='post-gemini-pequenos-negocios.html'), name='post_gemini_negocios'),
    path('post-plataforma-inventarios.html', TemplateView.as_view(template_name='post-plataforma-inventarios.html'), name='post_inventarios'),
    path('brochure-servicios.html', TemplateView.as_view(template_name='brochure-servicios.html'), name='brochure_servicios'),
    path('brochure-gallos-finos-peru.html', TemplateView.as_view(template_name='brochure-gallos-finos-peru.html'), name='brochure_gallos_finos'),
]
