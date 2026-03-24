from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # Aqui estamos dizendo que o nosso molde de usuário 
    # terá um campo extra para dizer se ele é um CLIENTE ou um AGENTE
    is_agent = models.BooleanField(default=False)
    is_customer = models.BooleanField(default=True)