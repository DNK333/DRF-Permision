from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AttractionViewSet, AttractionTicketsViewSet, TicketOrderViewSet


router = DefaultRouter()
router.register(r'attractions', AttractionViewSet)
router.register(r'tickets', AttractionTicketsViewSet)
router.register(r'orders', TicketOrderViewSet)

urlpatterns = [
    path('', include(router.urls)),
]