from django.contrib import admin
from .models import Varos, Utca, Bejelentes

# Register your models here.
admin.site.register(Varos)
admin.site.register(Utca)
admin.site.register(Bejelentes)
