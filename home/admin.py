from django.contrib import admin
from .models import Category, House
# Register your models here.

@admin.register(Category)
class AdminCatagory(admin.ModelAdmin):
    list_display = ['name','slug','created_at']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(House)
class AdminHouse(admin.ModelAdmin):
    list_display = ["title",'category','price','is_published','created_at']
    list_editable = ["is_published",]
    search_fields = ['title' ,]
    list_filter = ["category",'is_published']


