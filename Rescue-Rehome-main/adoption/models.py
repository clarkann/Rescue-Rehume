from django.db import models

class Pet(models.Model):
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('adopted', 'Adopted'),
    ]

    CATEGORY_CHOICES = [
        ('cats', 'Cats'),
        ('dogs', 'Dogs'),
    ]

    SEX_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
    ]

    WEIGHT_UNIT_CHOICES = [
        ('kg', 'kg'),
        ('lbs', 'lbs'),
    ]

    name = models.CharField(max_length=100)
    age = models.CharField(max_length=50)  # e.g., "3 years"
    breed = models.CharField(max_length=100)
    sex = models.CharField(max_length=10, choices=SEX_CHOICES, default='male')
    weight = models.DecimalField(max_digits=5, decimal_places=2)
    weight_unit = models.CharField(max_length=5, choices=WEIGHT_UNIT_CHOICES, default='kg')
    pet_illness = models.CharField(max_length=100, default='None')
    illness_description = models.TextField(blank=True)
    description = models.TextField()
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to='pet_images/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')

    def __str__(self):
        return self.name


class AdoptionApplication(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    pet = models.ForeignKey(Pet, on_delete=models.SET_NULL, null=True, blank=True)
    pet_category = models.CharField(max_length=10, choices=[('cats', 'Cat'), ('dogs', 'Dog')], blank=True, null=True)
    pet_name = models.CharField(max_length=100, blank=True, default='')
    message = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return f"Application from {self.full_name} - {self.submitted_at.strftime('%Y-%m-%d %H:%M')}"


class DonationApplication(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, choices=[('PHP', 'Peso (PHP)'), ('USD', 'Dollar (USD)')], default='PHP')
    receipt = models.FileField(upload_to='donation_receipts/', blank=True, null=True)
    message = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Donation from {self.full_name} - {self.submitted_at.strftime('%Y-%m-%d %H:%M')}"