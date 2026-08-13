from django import forms
from .models import *
from django.utils.translation import gettext_lazy
from django.contrib.auth.hashers import make_password


class RegForm(forms.ModelForm):
    class Meta:
        model=Account
        fields=['username','first_name','last_name','password','phone_no','address']
        widgets={'username':forms.TextInput(attrs={'placeholder':'enter the username'}),'password':forms.PasswordInput(attrs={'placeholder':'enter the password'})}
        help_texts={'username':gettext_lazy('please enter the username')}
        labels={'username':gettext_lazy('USERNAME')}

    def save(self):
        s=super().save(commit=False)
        s.password=make_password(self.cleaned_data['password'])
        print(self.cleaned_data)
        s.save()
        return s
    
class LoginForm(forms.Form):
    username=forms.CharField(max_length=30)
    password=forms.CharField(widget=forms.PasswordInput())