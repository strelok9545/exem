from django.contrib import admin
from django.contrib import admin
from .models import (
    Category,
    Product,
    Image,
    Comment,
    ProductLike,
    Cart,
    CartItem,
    Order,
    OrderItem
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    prepopulated_fields = {"slug": ("name",)}  # slug avtomatik
    search_fields = ('name',)
    list_per_page = 20


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price', 'is_active')
    prepopulated_fields = {"slug": ("name",)}
    list_filter = ('category', 'is_active')
    search_fields = ('name', 'description')
    list_per_page = 20



@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'image')
    list_filter = ('product',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'product', 'text', 'created_at')
    list_filter = ('product', 'user')
    search_fields = ('text',)
    date_hierarchy = 'created_at'


@admin.register(ProductLike)
class ProductLikeAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'product')
    list_filter = ('product', 'user')


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 1

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'user',)
    inlines = [CartItemInline]


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_price', 'created_at')
    inlines = [OrderItemInline]
    list_filter = ('user',)
    date_hierarchy = 'created_at'
