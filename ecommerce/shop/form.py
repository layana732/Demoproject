from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Category, Product


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1','password2')

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField()

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields='__all__'
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields=['name','description','image','price','category']


class StockForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['stock']
