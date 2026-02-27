from django.contrib import admin
from .models import Produto

# Register your models here.

class ProdutoAdmin(admin.ModelAdmin):
    prepopulated_fields={
        'slug' : ('nome',)
    }
    list_display=("nome","descricao")

admin.site.register(Produto, ProdutoAdmin)