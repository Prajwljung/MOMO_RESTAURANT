from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(Category)
admin.site.register(Testimonial)

@admin.register(MOMO)
class MomoAdmin(admin.ModelAdmin):
    list_display=['id','name','cat','price','image']
