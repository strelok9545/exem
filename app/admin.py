from django.contrib import admin


from django.contrib import admin
from .models import (
    User,
    Category,
    Product,
    Image,
    Comment,
    Order,
    OrderItem,
    UserProductLike
)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'phone', 'is_staff', 'is_active')
    search_fields = ('username', 'email', 'phone')
    list_filter = ('is_staff', 'is_active')
    ordering = ('username',)

# -----------------------------
# Category admin
# -----------------------------
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'parent')
    search_fields = ('name',)
    list_filter = ('parent',)

# -----------------------------
# Product admin
# -----------------------------
class ImageInline(admin.TabularInline):
    model = Image
    extra = 1

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'quantity', 'created_at')
    search_fields = ('name', 'description')
    list_filter = ('category', 'created_at')
    inlines = [ImageInline]

# -----------------------------
# Comment admin
# -----------------------------
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'created_at')
    search_fields = ('user__username', 'product__name', 'text')
    list_filter = ('created_at',)

# -----------------------------
# Order and OrderItem admin
# -----------------------------
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username',)
    inlines = [OrderItemInline]


@admin.register(UserProductLike)
class UserProductLikeAdmin(admin.ModelAdmin):
    list_display = ('user', 'product')
    search_fields = ('user__username', 'product__name')
