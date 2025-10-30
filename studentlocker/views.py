from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import StudentDocumentForm

@login_required
def upload_document(request):
    if request.method == 'POST':
        form = StudentDocumentForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)
            doc.student = request.user
            doc.save()
            return redirect('upload_document')  # or redirect to 'home'
    else:
        form = StudentDocumentForm()
    return render(request, 'upload.html', {'form': form})
