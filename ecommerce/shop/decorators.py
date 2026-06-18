from django.http import HttpResponse


def admin_required(func):
    def wrapper(request):
        if request.user.is_superuser == False:
            return HttpResponse('Admin user only')
        else:
            return func(request)
    return wrapper

# from django.shortcuts import render
# from django.contrib import messages
# def admin_required(func):
#     def wrapper(request):
#         if request.user.is_superuser == False:
#             messages.error(request,'you are not a administrator')
#             return render(request,'error.html')
#         else:
#             return func(request)
#     return wrapper