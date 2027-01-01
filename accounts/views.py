from django.shortcuts import render


def register_buyer(request):
    return render(request, 'accounts/register.html', {'role': 'Buyer'})


def register_seller(request):
    return render(request, 'accounts/register.html', {'role': 'Seller'})