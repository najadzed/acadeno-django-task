from rest_framework import serializers
from .models import Ticket

class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = '__all__'
        read_only_fields = ['created_by', 'created_at', 'updated_at']

    def validate(self, data):
        request = self.context['request']
        if request.user.role == 'agent' and 'assigned_agent' in data:
            raise serializers.ValidationError("Agents cannot reassign tickets.")
        return data
