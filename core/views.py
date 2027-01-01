from django.shortcuts import render


def home(request):
    categories = [
        {"name": "CNC Machines", "icon": "bi-gear-wide-connected", "desc": "Milling, turning & machining centers"},
        {"name": "Lathes", "icon": "bi-circle-square", "desc": "Center, turret & CNC lathes"},
        {"name": "Hydraulic Presses", "icon": "bi-arrow-down-square", "desc": "Power presses & deep drawing"},
        {"name": "Generators", "icon": "bi-lightning-charge", "desc": "Industrial DG sets & power backup"},
        {"name": "Packaging Machines", "icon": "bi-box-seam", "desc": "Sealing, wrapping & filling units"},
        {"name": "Printing Machines", "icon": "bi-printer", "desc": "Offset, flexo & digital presses"},
    ]
    return render(request, 'core/home.html', {'categories': categories})


def about(request):
    return render(request, 'core/about.html')


def how_it_works(request):
    return render(request, 'core/how_it_works.html')


def contact(request):
    submitted = False
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()
        if name and email and message:
            submitted = True
    return render(request, 'core/contact.html', {'submitted': submitted})


def seller_information(request):
    return render(request, 'core/seller_information.html')