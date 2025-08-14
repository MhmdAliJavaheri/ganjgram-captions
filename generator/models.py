from django.db import models


class UsageLog(models.Model):
    ip = models.CharField(max_length=64)
    created_at = models.DateTimeField(auto_now_add=True)
    product_title = models.CharField(max_length=200)
    tone = models.CharField(max_length=40)
    success = models.BooleanField(default=False)
    latency_ms = models.IntegerField(default=0)
    error = models.TextField(blank=True, default='')

    def __str__(self):
        return f"{self.ip} - {self.product_title} - {self.created_at:%Y-%m-%d %H:%M:%S}"
