from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm
def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            recipient = form.cleaned_data['recipient']
            message = form.cleaned_data['message']
            full_message = f"From: {name} <{email}>\n\n{message}"
            send_mail(
               subject=f'Message from {name}',
               message=message,
               from_email=settings.EMAIL_HOST_USER,
               recipient_list=[recipient],
               fail_silently=False,
            )
            return render(request, 'success.html')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})
