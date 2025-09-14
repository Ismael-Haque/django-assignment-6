from django.shortcuts import render


# Create your views here.
def app_2_view(request):
    context = {
        "title": "app-2",
    }
    return render(request, "app-2.html", context=context)
