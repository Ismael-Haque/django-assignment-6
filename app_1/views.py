from django.shortcuts import render


def app_1_view(request):
    context = {
        "title": "app-1",
    }
    return render(request, "app-1.html", context=context)
