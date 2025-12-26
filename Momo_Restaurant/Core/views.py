import re
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
import logging
import qrcode
logger=logging.getLogger("django")

from .models import *
import datetime

User = get_user_model()

# Create your views here.
def home(request):
    try:
        cat = Category.objects.all()
        catid = request.GET.get("category")

        if catid:
            momo = MOMO.objects.filter(cat=catid)
        else:
            momo = MOMO.objects.all()

        testimonial = Testimonial.objects.all()  # ✅ queryset

    except Exception as e:
        logger.error(e, exc_info=True)
        cat = []
        momo = []
        testimonial = []

    context = {
        "category": cat,
        "momo": momo,
        "testimonial": testimonial,
        "year": datetime.datetime.now().year
    }

    return render(request, 'core_html/home.html', context)
@login_required(login_url='log_in')
def getintouch(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message_text = request.POST.get('msg')

        # Save to database
        Get_In_Touch.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message_text
        )

        # Send email
        subject = "Testing"
        message = render_to_string(
            'core_html/email_msg.html',
            {'name': name}
        )
        from_email = "prajwoljungt@gmail.com"
        recipient_list = [email]

        email_msg = EmailMessage(subject, message, from_email, recipient_list)
        email_msg.content_subtype = "html"    # <-- Fix: render HTML email properly
        email_msg.send(fail_silently=True)

        return redirect('home')   # <-- Fix: Avoid form resubmission on refresh

    # GET request = return homepage
    return render(request, 'core_html/home.html', {
        'year': datetime.datetime.now().year
    })
@login_required(login_url='log_in')
def menu(request):
    cat = Category.objects.all()  # Fetch all categories
    qr=qrcode.make(f'http://127.0.0.1:8000{request.path}')
    qr.save("Core/static/images/qr.png")
    context = {
        "category": cat,
    }
    return render(request, 'core_html/menu.html', context)
@login_required(login_url='log_in')
def service(request):
    return render(request, 'core_html/service.html')
@login_required(login_url='log_in')
def contact(request):
    return render(request, 'core_html/contact.html')
@login_required(login_url='log_in')
def about(request):
    return render(request, 'core_html/aboutus.html')
@login_required(login_url='log_in')
def privacy(request):
    return render(request, 'core_html/privacy.html')
@login_required(login_url='log_in')
def support(request):
    return render(request, 'core_html/support.html')
@login_required(login_url='log_in')
def terms(request):
    return render(request, 'core_html/tems.html')

def register(request):
    if request.method == 'POST':
        fname = request.POST['first_name']
        lname = request.POST['last_name']
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        cpassword = request.POST['password1']

        # ✅ Password match check
        if password != cpassword:
            messages.error(request, "Password and confirm password do not match!")
            return redirect("register")

        errors = []

        # ✅ Username check
        if User.objects.filter(username=username).exists():
            errors.append("Username already exists")

        # ✅ Email check
        if User.objects.filter(email=email).exists():
            errors.append("Email already exists")

        # ✅ Password rules
        if not re.search(r"[A-Z]", password):
            errors.append("Password must contain at least one uppercase letter")

        if not re.search(r"\d", password):
            errors.append("Password must contain at least one digit")

        if not re.search(r"\W", password):
            errors.append("Password must contain at least one special character")

        # ✅ Django password validation
        try:
            validate_password(password)
        except ValidationError as e:
            errors.extend(e.messages)

        # ❌ If errors exist
        if errors:
            for error in errors:
                messages.error(request, error)
            return redirect("register")

        # ✅ Create user
        user = User.objects.create_user(
            first_name=fname,
            last_name=lname,
            username=username,
            email=email,
            password=password
        )

        # ✅ Send registration email
        subject = "Welcome to MOMOS Restaurant 🎉"
        message = render_to_string(
            'core_html/register_msg.html',
            {'name': fname}
        )

        email_msg = EmailMessage(
            subject,
            message,
            'prajwoljungt@gmail.com',
            [email]
        )
        email_msg.send(fail_silently=False)

        messages.success(request, "Account created successfully. Please log in.")
        return redirect("log_in")

    return render(request, 'login/register.html')


def log_in(request):
    next_url = request.GET.get('next', '')

    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")
        remember_me=request.POST.get('remember_me')

        next = request.POST.get('next', '')

        if not User.objects.filter(username=username).exists():
            messages.error(request, "Username is not registered yet")
            return redirect('log_in')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login Successfully.")
            if remember_me:
                request.session.set_expiry(120000)
            else:
                request.session.set_expiry(0)
            return redirect(next if next else "home")
        else:
            messages.error(request, "Password incorrect")
            return redirect("log_in")

    return render(request, 'login/login.html', {'next': next_url})
def log_out(request):
    logout(request)
    return redirect('log_in')

def change(request):
    form=PasswordChangeForm(user=request.user)
    if request.method == 'POST':
        form=PasswordChangeForm(user=request.user,data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('log_in')
        
    
    return render(request, 'login/change_password.html',{'form':form})
    
    