from django.contrib import admin
from .models import User, PetEssential

@admin.register(PetEssential)
class PetEssentialAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock')
    list_filter = ('category',)
    search_fields = ('name',)
    list_editable = ('price', 'stock')

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('uid', 'name', 'email', 'contact')
    search_fields = ('name', 'uid', 'email')