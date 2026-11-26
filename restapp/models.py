from django.db import models
from django.contrib.auth.models import User

class Attraction(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(max_length=1000)
    min_age = models.IntegerField()
    is_open = models.BooleanField()

    def __str__(self):
        return self.name

class AttractionTickets(models.Model):
    TICKET_TYPES =[ 
        ('adult', 'Взрослый'),
        ('child', 'Детский'),
        ('student', 'Студенческий'),
    ]
    

    attraction = models.ForeignKey(Attraction, on_delete=models.CASCADE)
    ticket_type = models.CharField(max_length=50, choices=TICKET_TYPES)
    price = models.IntegerField()
    place = models.CharField(max_length=50)
    name = models.CharField(max_length=50)
    quantity = models.IntegerField()
    image = models.ImageField(upload_to="Attractions", blank=True, null=True)

    def __str__(self):
        return f"{self.name} — {self.attraction.name} ({self.get_ticket_type_display()})"

class TicketOrder(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    ticket = models.ForeignKey("AttractionTickets", on_delete=models.PROTECT)
    quantity = models.IntegerField(default=1)
    purchased_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Заказ №{self.id} | {self.user.username} -> {self.ticket.name}"
        
