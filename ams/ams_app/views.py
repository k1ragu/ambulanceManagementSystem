
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import RegisterForm
from .models import Donation
from .utils import stk_push
from .models import ContactMessage


# HOME
def home(request):
    return render(request, 'home.html')


# ABOUT
def about(request):
    return render(request, 'about.html')


# SERVICES
def services(request):
    return render(request, 'services.html')


# CONTACT
def contact(request):
    return render(request, 'contact.html')


# REGISTER
def register_user(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(
                request,
                'Account created successfully!'
            )

            return redirect('home')

    else:
        form = RegisterForm()

    context = {
        'form': form
    }

    return render(
        request,
        'register.html',
        context
    )


# LOGIN
def login_user(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            messages.success(
                request,
                'Logged in successfully!'
            )

            return redirect('home')

        else:
            messages.error(
                request,
                'Invalid username or password'
            )

    return render(request, 'login.html')


# LOGOUT
def logout_user(request):
    logout(request)

    messages.success(
        request,
        'Logged out successfully!'
    )

    return redirect('login')



def donate(request):

    if request.method == 'POST':

        donor_name = request.POST.get(
            'donor_name'
        )

        phone_number = request.POST.get(
            'phone_number'
        )


        if phone_number.startswith('0'):
            phone_number = (
                '254' + phone_number[1:]
            )

        amount = request.POST.get(
            'amount'
        )

        message = request.POST.get(
            'message'
        )

        # SAVE DONATION
        donation = Donation.objects.create(
            donor_name=donor_name,
            phone_number=phone_number,
            amount=amount,
            message=message
        )

        # SEND STK PUSH
        response = stk_push(
            phone_number=phone_number,
            amount=amount
        )

        # SAVE IDS
        if response.get(
            'ResponseCode'
        ) == '0':

            donation.checkout_request_id = (
                response.get(
                    'CheckoutRequestID'
                )
            )

            donation.merchant_request_id = (
                response.get(
                    'MerchantRequestID'
                )
            )

            donation.payment_status = (
                'Request Sent'
            )

            donation.save()

            messages.success(
                request,
                'M-Pesa prompt sent! '
                'Check your phone.'
            )

        else:
            messages.error(
                request,
                'STK Push failed.'
            )

    return render(
        request,
        'donate.html'
    )


def contact_view(request):
    if request.method == 'POST':
        # Grab the values from the HTML input 'name' attributes
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Basic validation to ensure fields aren't blank
        if name and email and message:
            # Save the record into the database
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            # Send a confirmation alert back to the template
            messages.success(request, "Your message has been sent successfully!")
            return redirect('contact')
        else:
            messages.error(request, "Please fill out all required fields properly.")

    return render(request, 'contact.html')


def location_view(request):
    return render(request, 'location.html')     
