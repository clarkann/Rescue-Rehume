from django import forms
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import Pet, AdoptionApplication, DonationApplication


class DonationForm(forms.Form):
    first_name = forms.CharField(max_length=50, label='First Name')
    middle_name = forms.CharField(max_length=50, required=False, label='Middle Name (Optional)')
    last_name = forms.CharField(max_length=50, label='Last Name')
    email = forms.EmailField(required=False)
    amount = forms.DecimalField(max_digits=10, decimal_places=2)
    currency = forms.ChoiceField(choices=[('PHP', 'Peso (PHP)'), ('USD', 'Dollar (USD)')], initial='PHP')
    receipt = forms.FileField(required=True, label='Upload payment proof')
    message = forms.CharField(widget=forms.Textarea, required=False)


class AdoptionApplicationForm(forms.Form):
    PET_CATEGORY_CHOICES = [
        ('cats', 'Cat'),
        ('dogs', 'Dog'),
    ]
    full_name = forms.CharField(max_length=100)
    email = forms.EmailField()
    phone = forms.CharField(max_length=20)
    pet_category = forms.ChoiceField(choices=PET_CATEGORY_CHOICES, label='Pet Type')
    pet_name = forms.CharField(max_length=100, label='Pet Name')
    pet_id = forms.IntegerField(widget=forms.HiddenInput, required=False)
    message = forms.CharField(widget=forms.Textarea, required=False)


def home(request):
    return render(request, 'adoption/home.html')


def adopt(request):
    filter_value = request.GET.get('filter', 'all')
    pets = Pet.objects.all()
    if filter_value in ('cats', 'dogs'):
        pets = pets.filter(category=filter_value)
    return render(request, 'adoption/adopt.html', {
        'pets': pets,
        'filter': filter_value,
    })


def pet_detail(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)
    pets = Pet.objects.all()
    return render(request, 'adoption/pet_detail.html', {
        'pet': pet,
        'pets': pets,
    })


def donate(request):
    return render(request, 'adoption/donate.html')


def donation_form(request):
    form = DonationForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        first_name = form.cleaned_data['first_name'].strip()
        middle_name = form.cleaned_data['middle_name'].strip()
        last_name = form.cleaned_data['last_name'].strip()
        full_name = ' '.join(part for part in [first_name, middle_name, last_name] if part)

        DonationApplication.objects.create(
            full_name=full_name,
            email=form.cleaned_data['email'],
            amount=form.cleaned_data['amount'],
            currency=form.cleaned_data['currency'],
            receipt=form.cleaned_data.get('receipt'),
            message=form.cleaned_data['message'],
        )
        return render(request, 'adoption/donation_success.html')
    return render(request, 'adoption/donation_form.html', {
        'form': form,
    })


def adoption_form(request):
    initial = {'pet_id': request.GET.get('pet')} if request.method == 'GET' else None
    form = AdoptionApplicationForm(request.POST or None, initial=initial)
    if request.method == 'POST' and form.is_valid():
        pet_id = form.cleaned_data.get('pet_id')
        pet = Pet.objects.get(id=pet_id) if pet_id else None
        AdoptionApplication.objects.create(
            full_name=form.cleaned_data['full_name'],
            email=form.cleaned_data['email'],
            phone=form.cleaned_data['phone'],
            pet=pet,
            pet_category=form.cleaned_data['pet_category'],
            pet_name=form.cleaned_data['pet_name'],
            message=form.cleaned_data['message'],
        )
        return render(request, 'adoption/success.html')
    return render(request, 'adoption/adoption_form.html', {
        'form': form,
    })


def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('home')
        error = 'Invalid username or password.'
    return render(request, 'adoption/login.html', {
        'error': error,
    })


def signup(request):
    form = UserCreationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        auth_login(request, user)
        return redirect('home')
    return render(request, 'adoption/signup.html', {
        'form': form,
    })


def logout_view(request):
    auth_logout(request)
    return redirect('home')
