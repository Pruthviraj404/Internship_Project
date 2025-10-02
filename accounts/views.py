from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import SignupForm, ProfileForm
from .models import Profile

# Signup view
def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        profile_form = ProfileForm(request.POST, request.FILES)
        if form.is_valid() and profile_form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()

            # Redirect to login page after signup
            return redirect('login')
    else:
        form = SignupForm()
        profile_form = ProfileForm()

    return render(request, 'accounts/signup.html', {'form': form, 'profile_form': profile_form})

# Login view
def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            try:
                profile = user.profile
                if profile.user_type == 'patient':
                    return redirect('patient_dashboard')
                else:
                    return redirect('doctor_dashboard')
            except Profile.DoesNotExist:
                pass
        else:
            error = "Invalid username or password"
    return render(request, 'accounts/login.html', {'error': error})

# Logout view
def logout_view(request):
    logout(request)
    return redirect('login')

# Dashboards
def patient_dashboard(request):
    profile = request.user.profile
    return render(request, 'accounts/patient_dashboard.html', {'profile': profile})

def doctor_dashboard(request):
    profile = request.user.profile
    return render(request, 'accounts/doctor_dashboard.html', {'profile': profile})

# Home redirect
def home(request):
    return redirect('signup')
