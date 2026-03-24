from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

class MyUserAdmin(UserAdmin):
    #Aqui dizemos quais campos devem aparecer na lista principal
    list_display = ('username', 'email', 'is_agent', 'is_customer', 'is_staff')

    #Aqui dizemos para o Django incluir nossos campos na tela de edição
    fieldsets = UserAdmin.fieldsets + (
        ('Informações de papel no sistema', {'fields': ('is_agent', 'is_customer')}),
    )
admin.site.register(User, MyUserAdmin)