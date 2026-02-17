from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.core.mail import send_mail
from django.template.loader import render_to_string
from xhtml2pdf import pisa
from .forms import ProductForm
from .models import Product
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm()
    return render(request, 'add_product.html', {'form': form})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})
def download_pdf(request, pk):
    product = get_object_or_404(Product, pk=pk)
    html = render_to_string('product_pdf.html', {'product': product})
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{product.name}.pdf"'
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('Error generating PDF')
    return response

def send_email(request, pk):
    product = get_object_or_404(Product, pk=pk)
    subject = f"Product Info: {product.name}"
    message = f"Name: {product.name}\nDescription: {product.description}\nPrice: {product.price}"
    send_mail(subject, message, 'yourshop@example.com', ['owner@example.com'])
    return HttpResponse("Email sent successfully!")