from django.shortcuts import render, get_object_or_404

from polls.models import Phone


# Create your views here.

def home_page_view(request):
    phones = Phone.objects.all()
    context = {
        'phones': phones,
    }
    return render(request, 'index.html', context)



def phone_detail(request, pk):
    phone = get_object_or_404(Phone, pk=pk)
    return render(request, 'phone_detail.html', {'phone': phone})