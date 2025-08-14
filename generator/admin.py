from django.contrib import admin
from .models import UsageLog


@admin.register(UsageLog)
class UsageLogAdmin(admin.ModelAdmin):
    list_display = ('ip', 'product_title', 'tone', 'success', 'latency_ms', 'created_at')
    search_fields = ('ip', 'product_title', 'tone', 'error')
    list_filter = ('success', 'created_at')
