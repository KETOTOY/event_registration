from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .models import Official

# ── helper ──
def is_logged_in(request):
    return request.session.get('official_id')

# ── CUSTOMER VIEWS ──

def main(request):
    return render(request, 'customer/main.html')

def event(request):
    return render(request, 'customer/events.html')

def about(request):
    return render(request, 'customer/about.html')

def resident_login(request):
    return render(request, 'customer/res_login.html')


# ── STAFF LOGIN / LOGOUT ──

def login(request):
    if is_logged_in(request):
        return redirect('admin_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        try:
            official = Official.objects.get(username=username)

            # Try hashed password first
            if check_password(password, official.password):
                # Correct — set session
                request.session['official_id']       = official.official_id
                request.session['official_name']     = f"{official.firstname} {official.lastname}"
                request.session['official_email']    = official.email
                request.session['official_position'] = official.position
                return redirect('admin_dashboard')

            # Fallback: plain text password (old records not yet hashed)
            elif password == official.password:
                # Update to hashed for next time
                official.password = make_password(password)
                official.save()
                # Set session
                request.session['official_id']       = official.official_id
                request.session['official_name']     = f"{official.firstname} {official.lastname}"
                request.session['official_email']    = official.email
                request.session['official_position'] = official.position
                return redirect('admin_dashboard')

            else:
                messages.error(request, 'Incorrect password.')

        except Official.DoesNotExist:
            messages.error(request, 'Username not found.')

    return render(request, 'admin-part/login.html')


def staff_logout(request):
    print("LOGOUT CALLED - session before:", dict(request.session))
    request.session.flush()
    print("LOGOUT DONE - redirecting to login")
    return redirect('admin-login')


# ── ADMIN DASHBOARD ──

def admin_dashboard(request):
    if not is_logged_in(request):
        return redirect('login')
    return render(request, 'admin-part/dashboard.html')


# ── STAFF CRUD ──

def staff_list(request):
    if not is_logged_in(request):
        return redirect('login')
    officials = Official.objects.all().order_by('firstname')
    return render(request, 'admin-part/staff.html', {'officials': officials})

def staff_add(request):
    if not is_logged_in(request):
        return redirect('login')
    if request.method == 'POST':
        firstname      = request.POST.get('firstname')
        lastname       = request.POST.get('lastname')
        username       = request.POST.get('username')
        password       = request.POST.get('password')
        contact_number = request.POST.get('contact_number', '')
        email          = request.POST.get('email', '')
        position       = request.POST.get('position')

        if Official.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('staff_list')

        Official.objects.create(
            firstname=firstname,
            lastname=lastname,
            username=username,
            password=make_password(password),
            contact_number=contact_number,
            email=email,
            position=position,
        )
        messages.success(request, 'Staff added successfully.')
    return redirect('staff_list')

def staff_edit(request, official_id):
    if not is_logged_in(request):
        return redirect('login')
    official = get_object_or_404(Official, official_id=official_id)
    if request.method == 'POST':
        official.firstname      = request.POST.get('firstname')
        official.lastname       = request.POST.get('lastname')
        official.username       = request.POST.get('username')
        official.contact_number = request.POST.get('contact_number', '')
        official.email          = request.POST.get('email', '')
        official.position       = request.POST.get('position')

        new_password = request.POST.get('password')
        if new_password:
            official.password = make_password(new_password)

        official.save()
        messages.success(request, 'Staff updated successfully.')
    return redirect('staff_list')

def staff_delete(request, official_id):
    if not is_logged_in(request):
        return redirect('login')
    official = get_object_or_404(Official, official_id=official_id)
    if request.method == 'POST':
        official.delete()
        messages.success(request, 'Staff deleted successfully.')
    return redirect('staff_list')