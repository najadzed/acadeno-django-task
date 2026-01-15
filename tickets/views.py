from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter

from .models import Ticket
from .serializers import TicketSerializer

class TicketViewSet(viewsets.ModelViewSet):
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['status', 'priority', 'assigned_agent']
    ordering_fields = ['created_at', 'priority']

    def get_queryset(self):
        user = self.request.user

        if user.role == 'admin':
            return Ticket.objects.all()

        if user.role == 'agent':
            return Ticket.objects.filter(assigned_agent=user)

        return Ticket.objects.filter(created_by=user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def update(self, request, *args, **kwargs):
        ticket = self.get_object()
        if request.user.role == 'agent' and ticket.assigned_agent != request.user:
            return Response({"detail": "Not allowed"}, status=403)
        return super().update(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        ticket = self.get_object()
        if request.user.role == 'agent' and ticket.assigned_agent != request.user:
            return Response({"detail": "Not allowed"}, status=403)
        return super().partial_update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        ticket = self.get_object()
        ticket.status = 'closed'
        ticket.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
