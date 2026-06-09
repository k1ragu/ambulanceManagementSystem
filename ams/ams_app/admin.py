from django.contrib import admin
from .models import Donation
from .models import ContactMessage


admin.site.register(Donation)
admin.site.register(ContactMessage)

class ContactMessageAdmin(admin.ModelAdmin):
    # Columns displayed in the main table list view
    list_display = ('name', 'email', 'subject', 'created_at')
    
    # Filter sidebar on the right to drill down by date
    list_filter = ('created_at',)
    
    # Search bar functionality to locate specific senders or keywords
    search_fields = ('name', 'email', 'subject', 'message')
    
    # Makes fields read-only so you don't accidentally edit a user's message
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at')