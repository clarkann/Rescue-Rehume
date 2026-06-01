from django.contrib import admin
from .models import Pet, AdoptionApplication, DonationApplication

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ('name', 'breed', 'category', 'sex', 'age', 'status')
    list_filter = ('category', 'sex', 'breed', 'status')
    search_fields = ('name', 'breed', 'description')
    fields = ('name', 'age', 'breed', 'sex', 'weight', 'weight_unit', 'pet_illness', 'illness_description', 'description', 'category', 'image', 'status')

def mark_as_adopted(modeladmin, request, queryset):
    for app in queryset:
        if app.pet and app.status == 'pending':
            app.status = 'approved'
            app.pet.status = 'adopted'
            app.save()
            app.pet.save()
mark_as_adopted.short_description = "Approve and mark pet as adopted"

@admin.register(AdoptionApplication)
class AdoptionApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'pet', 'pet_category', 'pet_name', 'status', 'submitted_at')
    list_filter = ('submitted_at', 'pet', 'pet_category', 'status')
    search_fields = ('full_name', 'email', 'phone')
    readonly_fields = ('submitted_at',)
    fields = ('full_name', 'email', 'phone', 'pet', 'pet_category', 'pet_name', 'message', 'status', 'submitted_at')
    actions = [mark_as_adopted]


@admin.register(DonationApplication)
class DonationApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'amount', 'currency', 'submitted_at')
    list_filter = ('submitted_at', 'currency')
    search_fields = ('full_name', 'email')
    readonly_fields = ('submitted_at',)
    fields = ('full_name', 'email', 'amount', 'currency', 'receipt', 'message', 'submitted_at')