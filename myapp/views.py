from django.shortcuts import render
from django.http import HttpResponse
from .forms import ContactForm

# Create your views here.
def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            return render(request, 'myapp/summary.html', {'data': form.cleaned_data})
    else:
        form = ContactForm()

    return render(request, 'myapp/student-info.html', {'form': form})