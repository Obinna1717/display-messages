
from django.shortcuts import redirect, render
from django.http import HttpResponse
from .forms import ContactForm
from .models import Contact, Message

def home(request):
    return HttpResponse("Welcome to SwiftBuy!")

# def contact_view(request):
#     if request.method == "POST":
#         form = ContactForm(request.POST)
#         if form.is_valid():
        
#             contact = Contact.objects.create(
#                 name=form.cleaned_data['name'],
#                 email=form.cleaned_data['email'],
#                 message=form.cleaned_data['message']
#             )    
#             return HttpResponse('contact_success', contact.name)
#     else:
#         form = ContactForm()

#     return render(request, 'Shop/contact.html', {'form': form})

def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()  
            return redirect('contact_success') 
    else:
        form = ContactForm()

    return render(request, 'Shop/contact.html', {'form': form})

def contact_success(request):
    return HttpResponse("Your message has been sent successfully!")

def users_message(request):
    users_messages = Contact.objects.all()
    return render(request, 'shop/messages.html', {'messages': users_messages})
# Create your views here.
