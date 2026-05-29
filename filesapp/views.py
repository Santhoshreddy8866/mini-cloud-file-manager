from django.shortcuts import render, redirect
from .forms import FileUploadForm
from .models import FileUpload


def home(request):
    files = FileUpload.objects.all().order_by('-uploaded_at')

    if request.method == 'POST':
        form = FileUploadForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = FileUploadForm()

    return render(request, 'home.html', {
        'form': form,
        'files': files
    })