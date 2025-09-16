from django.shortcuts import render, get_object_or_404
from .models import MenuItem

def menu_list(request):
    items = MenuItem.objects.all().order_by('name')  # alphabetical order
    return render(request, 'menu/menu_list.html', {'items': items})

def menu_item_detail(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)
    return render(request, 'menu/menu_item.html', {'item': item})
