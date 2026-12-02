import io, os, hmac, hashlib
from django.contrib import messages
from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from reportlab.pdfgen import canvas
from .forms import ApplicationForm
from .models import Application
FEE_PAISE=50000
def home(request): return render(request,"home.html")
def apply(request):
    if request.method=="POST":
        form=ApplicationForm(request.POST)
        if form.is_valid():
            obj=form.save(commit=False); obj.fee_paise=FEE_PAISE; obj.save()
            return redirect("status",application_id=obj.application_id)
    else: form=ApplicationForm()
    return render(request,"apply.html",{"form":form,"fee":500})
def status(request,application_id):
    obj=get_object_or_404(Application,application_id=application_id)
    ready=bool(os.getenv("RAZORPAY_KEY_ID") and os.getenv("RAZORPAY_KEY_SECRET"))
    return render(request,"status.html",{"application":obj,"payment_ready":ready})
@require_POST
def create_payment(request,application_id):
    obj=get_object_or_404(Application,application_id=application_id)
    if obj.payment_status=="PAID": return redirect("receipt",application_id=obj.application_id)
    kid,secret=os.getenv("RAZORPAY_KEY_ID"),os.getenv("RAZORPAY_KEY_SECRET")
    if not kid or not secret:
        messages.error(request,"Payment gateway is not configured. No money has been collected.")
        return redirect("status",application_id=obj.application_id)
    import razorpay
    client=razorpay.Client(auth=(kid,secret))
    order=client.order.create({"amount":obj.fee_paise,"currency":"INR","receipt":str(obj.application_id)})
    obj.payment_order_id=order["id"]; obj.save(update_fields=["payment_order_id"])
    return render(request,"checkout.html",{"application":obj,"order":order,"key_id":kid})
@require_POST
def verify_payment(request):
    app_id=request.POST.get("application_id",""); pid=request.POST.get("razorpay_payment_id","")
    oid=request.POST.get("razorpay_order_id",""); sig=request.POST.get("razorpay_signature","")
    obj=get_object_or_404(Application,application_id=app_id); secret=os.getenv("RAZORPAY_KEY_SECRET","")
    expected=hmac.new(secret.encode(),f"{oid}|{pid}".encode(),hashlib.sha256).hexdigest()
    if not secret or not hmac.compare_digest(expected,sig) or oid!=obj.payment_order_id:
        return HttpResponseBadRequest("Payment verification failed.")
    obj.payment_status="PAID"; obj.payment_id=pid; obj.save(update_fields=["payment_status","payment_id"])
    return redirect("receipt",application_id=obj.application_id)
def receipt(request,application_id):
    obj=get_object_or_404(Application,application_id=application_id,payment_status="PAID")
    buf=io.BytesIO(); pdf=canvas.Canvas(buf); pdf.setTitle("FormSaathi Receipt")
    pdf.setFont("Helvetica-Bold",18); pdf.drawString(55,790,"FormSaathi - Payment Receipt")
    pdf.setFont("Helvetica",11)
    lines=[f"Receipt / Application ID: {obj.application_id}",f"Name: {obj.full_name}",f"Email: {obj.email}",f"Service: {obj.purpose}","Amount paid: INR 500.00",f"Payment reference: {obj.payment_id}",f"Date: {obj.created_at.strftime('%d-%m-%Y %H:%M')}"]
    y=745
    for line in lines: pdf.drawString(55,y,line); y-=28
    pdf.drawString(55,y-20,"Independent service receipt. Not an official bank/government receipt.")
    pdf.save(); response=HttpResponse(buf.getvalue(),content_type="application/pdf")
    response["Content-Disposition"]=f'attachment; filename="receipt-{obj.application_id}.pdf"'
    return response


def demo(request):
    return render(request, "demo.html")
