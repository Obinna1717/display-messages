from django import forms

from Shop.models import Contact



class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'message']
        
        
# class ContactForm():
#     name = forms.CharField(max_length=100)
#     email = forms.EmailField()
#     message = forms.CharField(max_length=500, widget=forms.Textarea)