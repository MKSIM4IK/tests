from django.http import JsonResponse

def greeting(request):
    return JsonResponse({"повідомлення": "Привіт, світ!"})

def calculate_sum(request):
    a = int(request.GET.get("a", 0))
    b = int(request.GET.get("b", 0))
    return JsonResponse({"сума": a + b})

def status(request):
    return JsonResponse({"стан": "успішно"})

def items_list(request):
    items = ["яблуко", "банан", "вишня"]
    return JsonResponse({"товари": items})

def error_message(request):
    return JsonResponse({"помилка": "Сталася помилка"}, status=400)
