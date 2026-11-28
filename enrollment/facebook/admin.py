from django.contrib import admin

from .models import FacebookProfile


@admin.register(FacebookProfile)
class FacebookProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'location', 'workplace')
