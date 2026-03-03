from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("gallery/", views.gallery, name="gallery"),
    path("cart/", views.view_cart, name="view_cart"),
    path("add-to-cart/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("remove-from-cart/<int:product_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("form/", views.form, name="form"),
    path("form/ins/", views.insertuser, name='ins'),
    path("table/", views.viewuser, name="table"),
    path("delete/<str:uid>/", views.deleteuser, name="deleteuser"),
]