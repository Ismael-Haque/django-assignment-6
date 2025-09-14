from django.shortcuts import render


# Create your views here.
def app_3_view(request):
    context = {
        "title": "app-3",
    }
    return render(request, "app-3.html", context=context)
