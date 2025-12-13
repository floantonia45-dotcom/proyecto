from django.urls import path
from . import views

urlpatterns = [

    # ======================
    # PÁGINA PRINCIPAL
    # ======================
    path('', views.index1, name='index'),

    # ======================
    # AUTENTICACIÓN
    # ======================
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),

    # ======================
    # PÁGINAS GENERALES
    # ======================
    path('historia/', views.index3, name='index3'),
    path('recetas/', views.index4, name='index4'),
    path('mis-recetas/', views.index5, name='index5'),

    # ======================
    # CREAR / EDITAR RECETA (MISMA VISTA)
    # ======================
    path('crear-receta/', views.index8, name='index8'),
    path('editar-receta/<int:id>/', views.index8, name='editar_receta'),

    # ======================
    # RUTA DEL BOTÓN "CREAR"
    # ======================
    path('crear/', views.crear_router, name='crear_router'),

    # ======================
    # ELIMINAR RECETA
    # ======================
    path('receta/eliminar/<int:id>/', views.confirmar_eliminar, name='confirmar_eliminar'),
    path('receta/eliminar/<int:id>/confirmar/', views.eliminar_receta, name='eliminar_receta'),
]
