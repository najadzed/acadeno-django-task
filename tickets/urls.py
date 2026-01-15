from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView
from tickets.views import TicketViewSet

router = DefaultRouter()
router.register('tickets', TicketViewSet, basename='tickets')

urlpatterns = [
    path('auth/login/', TokenObtainPairView.as_view()),
    path('', include(router.urls)),
]
