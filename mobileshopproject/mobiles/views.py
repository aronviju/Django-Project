from django.shortcuts import render, redirect, get_object_or_404
from .models import Mobile


def get_form_data(request):
    """Read the four form fields from the submitted POST data."""
    return {
        'model_name': request.POST.get('model_name', '').strip(),
        'brand': request.POST.get('brand', '').strip(),
        'colour': request.POST.get('colour', '').strip(),
        'price': request.POST.get('price', '').strip(),
    }


def home(request):
    """Home page."""
    return render(request, 'mobiles/home.html')


def add_mobile(request):
    """CREATE: show an empty form, and save a new mobile when submitted."""
    if request.method == 'POST':
        data = get_form_data(request)

        # Server-side check (in case JavaScript is turned off)
        if '' in data.values():
            return render(request, 'mobiles/add_mobile.html', {
                'mobile': data,
                'error': 'All fields are required.',
            })

        Mobile.objects.create(**data)
        return redirect('mobile_list')

    return render(request, 'mobiles/add_mobile.html')


def mobile_list(request):
    """READ: show all mobiles in a table."""
    mobiles = Mobile.objects.all().order_by('id')
    return render(request, 'mobiles/mobile_list.html', {'mobiles': mobiles})


def edit_mobile(request, id):
    """UPDATE: show a pre-filled form, and save the changes when submitted."""
    mobile = get_object_or_404(Mobile, id=id)

    if request.method == 'POST':
        data = get_form_data(request)

        if '' in data.values():
            return render(request, 'mobiles/edit_mobile.html', {
                'mobile': mobile,
                'error': 'All fields are required.',
            })

        mobile.model_name = data['model_name']
        mobile.brand = data['brand']
        mobile.colour = data['colour']
        mobile.price = data['price']
        mobile.save()
        return redirect('mobile_list')

    return render(request, 'mobiles/edit_mobile.html', {'mobile': mobile})


def delete_mobile(request, id):
    """DELETE: remove the selected mobile from the database."""
    mobile = get_object_or_404(Mobile, id=id)

    if request.method == 'POST':
        mobile.delete()

    return redirect('mobile_list')
