from rest_framework import serializers


class GatewayPaymentSerializer(serializers.Serializer):

    amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        min_value=0.01
    )

    scenario = serializers.ChoiceField(
        choices=['success', 'failure', 'slow', 'invalid'],
        default='success'
    )