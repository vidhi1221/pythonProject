from django.shortcuts import render
from base_App.models import *
from base_App.models import BookTable


# Create your views here.
def HomeView(request):
    items = Item.objects.all()
    list = ItemList.objects.all()
    review = Feedback.objects.all()
    return render(request,'home.html',{'items':items,'list':list,'review':review})

def AboutView(request):
    data = AboutUs.objects.all()
    return render(request,'about.html',{'data':data})

def MenuView(request):
    items = Item.objects.all()
    list = ItemList.objects.all()
    return render(request,'menu.html',{'items':items,'list':list})

def BookTableView(request):

    if request.method == 'POST':
        user_name = request.POST.get('user_name')
        phone_number = request.POST.get('phone_number')
        email = request.POST.get('email')
        bookingDate = request.POST.get('booking_Date')
        total_person = request.POST.get('total_person')

        if user_name != '' and len(phone_number) == 10 and email != '' and total_person != '0' and bookingDate != '':
            data = BookTable(name=user_name, phone_number=phone_number,
                            email=email, total_person=total_person,
                            booking_date=bookingDate)
            data.save()

    return render(request,'booktable.html')

def FeedbackView(request):
    review = Feedback.objects.all()
    return render(request,'feedback.html',{'review':review})

def LoginView(request):
    return render(request,'login.html')

