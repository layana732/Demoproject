from itertools import product

from django.shortcuts import render,redirect
from django.views import View

from .models import Category,Product
from .form import SignUpForm,LoginForm,CategoryForm,ProductForm,StockForm

from shop.decorators import admin_required
# Create your views here.
class Categories(View):
    def get(self, request):
        c=Category.objects.all()
        context = {'categories':c}
        return render(request, 'categories.html',context)
class Products(View):
    def get(self, request,i):
        c=Category.objects.get(id=i)
        context = {'categories':c}
        return render(request, 'products.html',context)
class Productdetail(View):
    def get(self, request,i):
        p=Product.objects.get(id=i)
        context = {'product':p}
        return render(request, 'productdetail.html',context)

class Register(View):
    def post(self,request):
        form_instance = SignUpForm(request.POST)
        if form_instance.is_valid():

            form_instance.save()
            return redirect('shop:login')
        context = {'form':form_instance}
        return render(request,'register.html',context)
    def get(self,request):
        form_instance=SignUpForm()
        context = {'form':form_instance}
        return render(request,'register.html',context)
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
class Login(View):
    def get(self,request):
        form_instance=LoginForm()
        context = {'form':form_instance}
        return render(request,'login.html',context)
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)
            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)
            if user:
                login(request,user)
                print(request.user)
                return redirect('categories')
            else:
                messages.error(request,'Login Unsuccessful.Invalid User Credentials')
                return redirect('shop:login')
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
@method_decorator(login_required,name='dispatch')
class Logout(View):
    def get(self,request):
        logout(request)
        print(request.user)
        return redirect('shop:login')
@method_decorator(admin_required,name='dispatch')
@method_decorator(login_required,name='dispatch')
class AddCategory(View):
    def post(self,request):
        form_instance = CategoryForm(request.POST,request.FILES)
        if form_instance.is_valid():

            form_instance.save()
            return redirect('categories')
    def get(self,request):
        form_instance=CategoryForm()
        context = {'form':form_instance}
        return render(request,'addcategory.html',context)
@method_decorator(login_required,name='dispatch')
@method_decorator(admin_required,name='dispatch')
class AddProduct(View):
    def post(self,request):
        form_instance = ProductForm(request.POST,request.FILES)
        if form_instance.is_valid():

            form_instance.save()
            return redirect('categories')

    def get(self,request):
        form_instance=ProductForm()
        context = {'form':form_instance}
        return render(request,'addproduct.html',context)
@method_decorator(admin_required,name='dispatch')
class AddStock(View):
    def post(self,request,i):
        p=Product.objects.get(id=i)
        form_instance = StockForm(request.POST,instance=p)
        if form_instance.is_valid():

            form_instance.save()
            return redirect('categories')
    def get(self,request,i):
        p=Product.objects.get(id=i)
        form_instance=StockForm(instance=p)
        context = {'form':form_instance}
        return render(request,'addstock.html',context)

