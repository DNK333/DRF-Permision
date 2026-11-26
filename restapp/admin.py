from django.contrib import admin
from .models import Attraction, AttractionTickets, TicketOrder

@admin.register(Attraction)
class AttractionAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'is_open', 'min_age')
    list_filter = ('is_open',)
    search_fields = ('name',)

@admin.register(AttractionTickets)
class AttractionTicketsAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'attraction', 'price', 'quantity', 'place')
    list_filter = ('ticket_type', 'place', 'attraction')
    search_fields = ('name', 'place')

@admin.register(TicketOrder)
class TicketOrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'ticket', 'quantity', 'purchased_at')
    list_filter = ('purchased_at', 'user')
