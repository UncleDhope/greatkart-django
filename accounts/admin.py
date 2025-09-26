from django.contrib import admin
from .models import Account
from django.contrib.auth.admin import UserAdmin


# Register your models here.
# Customising the password for the django admin
class AccountAdmin(UserAdmin):
    # listing and displaying data from the database to the table
    list_display = ('email', 'first_name', 'last_name', 'username', 'last_login', 'date_joined', 'is_active')
    list_display_links = ('email', 'first_name', 'last_name')  # creates a link for data
    filter_horizontal = ()  # displays data in horizontal format
    list_filter = ()  # provides an option to filter data
    readonly_fields = ('last_login', 'date_joined')  # shows data in read only
    fieldsets = ()
    ordering = ('-date_joined',)  # descending order


admin.site.register(Account, AccountAdmin)
