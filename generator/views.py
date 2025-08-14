import time
from django.shortcuts import render
from django.http import HttpResponseBadRequest, HttpResponse
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from django.conf import settings
from .models import UsageLog
from .services.generator import generate_captions


def client_ip(request):
    xff = request.META.get("HTTP_X_FORWARDED_FOR")
    if xff:
        return xff.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR", "unknown")


def index(request):
    return render(request, "generator/index.html", {})


@require_http_methods(["POST"])
def generate(request):
    ip = client_ip(request)
    start_of_day = timezone.now().astimezone().replace(hour=0, minute=0, second=0, microsecond=0)
    used_today = UsageLog.objects.filter(ip=ip, created_at__gte=start_of_day).count()
    if used_today >= settings.FREE_DAILY_LIMIT:
        return HttpResponse('<div class="p-4 rounded-xl bg-red-50 border border-red-200">'
                            '<p class="font-semibold text-red-700">سقف استفاده رایگان امروز پر شده است.</p>'
                            '<p class="text-sm text-red-600 mt-1">فردا دوباره امتحان کنید یا پلن حرفه اي را فعال کنید.</p>'
                            '</div>', content_type="text/html")
    product_title = request.POST.get("product_title", "").strip()[:200]
    description = request.POST.get("description", "").strip()[:1000]
    tone = request.POST.get("tone", "محاوره اي").strip()[:40]
    keywords = request.POST.get("keywords", "").strip()[:200]
    variants = int(request.POST.get("variants", "3") or "3")
    if not product_title:
        return HttpResponseBadRequest("title required")
    log = UsageLog(ip=ip, product_title=product_title, tone=tone)
    t0 = time.time()
    try:
        data = generate_captions(product_title, description, tone, keywords, variants=variants)
        latency = int((time.time() - t0) * 1000)
        log.success = True
        log.latency_ms = latency
        log.save()
        return render(request, "generator/_results.html", {"data": data, "latency": latency})
    except Exception as e:
        log.success = False
        log.error = str(e)[:4000]
        log.save()
        return HttpResponse('<div class="p-4 rounded-xl bg-red-50 border border-red-200">'
                            '<p class="font-semibold text-red-700">خطا در توليد محتوا</p>'
                            f'<pre class="text-xs mt-2 overflow-auto">{str(e)}</pre>'
                            '</div>', content_type="text/html")
