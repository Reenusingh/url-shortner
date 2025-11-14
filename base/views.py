from django.shortcuts import render, redirect, get_object_or_404
from .models import ShortURL

def index(request):
    new_url = None
    if request.method == 'POST':
        original = request.POST.get('original')
        obj = ShortURL.objects.create(original_url=original)
        new_url = request.build_absolute_uri(obj.short_code)
    return render(request, 'base/index.html', {'new_url': new_url})

def redirect_url(request, code):
    obj = get_object_or_404(ShortURL, short_code=code)
    return redirect(obj.original_url)