from django.contrib import admin
from .models import Medicine, Patient, Supplier, Bill, BillItem
from datetime import date, timedelta

admin.site.site_header = "Medicine Inventory Management System"
admin.site.site_title = "Medicine Inventory Admin"
admin.site.index_title = "Administration Panel"

class MedicineAdmin(admin.ModelAdmin):
    list_display = ('name', 'stock', 'stock_status', 'expiry_date', 'expiry_status')

    def stock_status(self, obj):
        if obj.stock == 0:
            return "❌ Out of Stock"
        elif obj.stock <= 10:
            return "⚠ Low Stock"
        else:
            return "✅ Available"

    stock_status.short_description = "Stock Status"

    def expiry_status(self, obj):
        if obj.expiry_date < date.today():
            return "❌ Expired"
        elif obj.expiry_date <= date.today() + timedelta(days=30):
            return "⚠ Near Expiry"
        else:
            return "✅ Safe"

    expiry_status.short_description = "Expiry Status"

admin.site.register(Medicine, MedicineAdmin)
admin.site.register(Patient)
admin.site.register(Supplier)
admin.site.register(Bill)
admin.site.register(BillItem)
