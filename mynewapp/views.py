from django.shortcuts import render, get_object_or_404, redirect
from .models import User, PetEssential

def index(request):
    return render(request, 'index.html')

def gallery(request):
    products = PetEssential.objects.all()
    context = {
        'sections': {
            'Food': products.filter(category='Food'),
            'Toys': products.filter(category='Toys'),
            'Grooming': products.filter(category='Grooming'),
            'Accessories': products.filter(category='Accessories'),
        }
    }
    return render(request, 'gallery.html', context)

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    p_id = str(product_id)
    cart[p_id] = cart.get(p_id, 0) + 1
    request.session['cart'] = cart
    return redirect('gallery')

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    p_id = str(product_id)
    if p_id in cart:
        del cart[p_id]
    request.session['cart'] = cart
    return redirect('view_cart')

def view_cart(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    for p_id, qty in cart.items():
        product = get_object_or_404(PetEssential, id=p_id)
        subtotal = product.price * qty
        total += subtotal
        cart_items.append({'product': product, 'quantity': qty, 'subtotal': subtotal})
    return render(request, 'cart.html', {'cart_items': cart_items, 'total': total})

def form(request): return render(request, 'form.html')

def insertuser(request):
    if request.method == "POST":
        User.objects.create(
            uid=request.POST.get('uid'),
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            contact=request.POST.get('contact')
        )
    return redirect('table')

def viewuser(request):
    users = User.objects.all()
    return render(request, 'table.html', {'users': users})

def deleteuser(request, uid):
    user = get_object_or_404(User, uid=uid)
    user.delete()
    return redirect('table')