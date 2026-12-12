from django.contrib import admin
from .models import ContactMessage, Customer, Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("customer__email", "customer__first_name")
    inlines = [OrderItemInline]


admin.site.register(Customer)
admin.site.register(ContactMessage)
