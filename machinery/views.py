from django.shortcuts import render


def machinery_list(request):
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()
    return render(request, 'machinery/list.html', {
        'query': query,
        'category': category,
    })