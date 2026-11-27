from django.contrib import admin
from .models import Fascinator


@admin.register(Fascinator)
class FascinatorAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'is_available', 'date_uploaded')
    list_filter = ('is_available', 'date_uploaded')
    search_fields = ('name', 'description')
