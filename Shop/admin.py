from django.contrib import admin
from .models import Contact, Product, Category, Message


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    
     def __str__(self):
        return self.name
    
     list_display = ('name', 'price')
     search_fields = ('name',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    def __str__(self):
        return self.name

    list_display = ('name',)
    search_fields = ('name',)
    
class MessageInline(admin.TabularInline):
    model = Message
    extra = 0
    readonly_fields = ('subject', 'body', 'created_at')    
    
@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    def __str__(self):
        return self.name

    list_display = ('contact', 'subject', 'created_at')
    search_fields = ('subject', 'body')

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    def __str__(self):
        return self.name

    list_display = ('name', 'email')
    search_fields = ('name', 'email')    