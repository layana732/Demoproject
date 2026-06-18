from django.shortcuts import render,redirect
from django.views import View
import razorpay

from cart.models import Cart
from shop.models import Product

from .forms import Checkoutform
from .models import Order,OrderItems


# Create your views here.
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
@method_decorator(login_required,name='dispatch')
class Addtocart(View):
    def get(self,request,i):
        u=request.user#logged user
        p=Product.objects.get(id=i)# product selected by user
        try:
            c=Cart.objects.get(user=u,product=p)#check whether the product is already added to cart
            c.quantity+=1                                 #table by the logged in user.if yes increments quantity by 1           c.quantity+=1
            c.save()
        except:# else,creates a new cart record with quantity 1
            c=Cart.objects.create(user=u,product=p,quantity=1)
            c.save()

        return redirect ('cart:cartview')

class Cartdecrement(View):
    def get(self,request,i):
            c=Cart.objects.get(id=i)#check whether the product is already added to cart
            if(c.quantity>1):
                c.quantity-=1                                 #table by the logged in user.if yes increments quantity by 1           c.quantity+=1
                c.save()
            else:
                c.delete()

            return redirect ('cart:cartview')
class Cartremove(View):
    def get(self,request,i):
            c=Cart.objects.get(id=i)#check whether the product is already added to cart
            c.delete()
            return redirect ('cart:cartview')
@method_decorator(login_required,name='dispatch')
class CartView(View):
    def get(self,request):
        c=Cart.objects.filter(user=request.user)
        total=0
        for i in c:
            total=total+i.subtotal()
        context={'cart':c,'total':total}

        return render(request,'cart.html',context)



import uuid
@method_decorator(login_required,name='dispatch')
class Checkout(View):
    def post(self,request):
        form_instance=Checkoutform(request.POST)
        if form_instance.is_valid():
            o=form_instance.save(commit=False)#temperorarly save the records
            #user
            u=request.user
            o.user=u

            # amount
            c=Cart.objects.filter(user=u)
            total=0
            for i in c:
                total+=i.subtotal()
            o.amount=total
            o.save()

            if(o.payment_method=='ONLINE'):
                #razorpay client connection
                client=razorpay.Client(auth=('rzp_test_T1ohESGkIxWENw','r6jmQa32Sb3v1p2CVTGaHYwS'))
                print(client)
                #create an order using client object
                response_payment=client.order.create(dict(amount=total*100,currency='INR'))
                print(response_payment)

                o.order_id=response_payment['id']
                o.save()
                context = {'payment': response_payment}
                return render(request, 'payment.html', context)
            else:#COD
                #order_id --manually creates order id for cod order
                id='ord_cod'+uuid.uuid4().hex[:14]
                o.order_id=id
                o.is_ordered=True
                o.save()
                #order items
                c = Cart.objects.filter(user=request.user)
                for i in c:
                    item = OrderItems.objects.create(order=o, product=i.product, quantity=i.quantity)
                    item.save()
                    item.product.stock -= item.quantity
                    item.product.save()
                # cart
                c.delete()
                return render(request,'payment.html')

    def get(self,request):
        form_instance=Checkoutform()
        context={'form':form_instance}
        return render(request,'checkout.html',context)
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
@method_decorator(login_required,name='dispatch')
@method_decorator(csrf_exempt,name='dispatch')
class Paymentsuccess(View):
    def post(self,request):
        print(request.POST)
        id=request.POST.get('razorpay_order_id')
        #order
        o=Order.objects.get(order_id=id)
        o.is_ordered=True
        o.save()
        #order_items
        c=Cart.objects.filter(user=request.user)
        for i in c:
            item=OrderItems.objects.create(order=o,product=i.product,quantity=i.quantity)
            item.save()
            item.product.stock-=item.quantity
            item.product.save()
        #cart
        c.delete()
        return render(request,'paymentsuccess.html')

class OrderSummery(View):
    def get(self,request):
         o=Order.objects.filter(user=request.user)
         context={'order':o}
         return render(request,'ordersummery.html',context)