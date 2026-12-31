from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Payment

        fields = [
            'id',
            'amount',
            'status',
            'transaction_id',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'status',
            'transaction_id',
            'created_at',
        ]


class MockPaymentSerializer(serializers.Serializer):

    amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        min_value=0.01
    )

    scenario = serializers.ChoiceField(
        choices=[
            'success',
            'failure',
            'slow',
            'invalid'
        ],
        default='success'
    )