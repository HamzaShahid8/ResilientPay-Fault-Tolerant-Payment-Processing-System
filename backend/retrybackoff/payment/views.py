import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Payment
from .serializers import PaymentSerializer, MockPaymentSerializer
from .services import call_payment_gateway


@api_view(['POST'])
def mock_payment(request):

    serializer = MockPaymentSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    amount = serializer.validated_data['amount']
    scenario = serializer.validated_data['scenario']

    # Step 1: Create payment with pending status
    payment = Payment.objects.create(
        amount=amount,
        status='pending'
    )

    # Step 2: Call external payment gateway
    try:
        gateway_response = call_payment_gateway(amount, scenario)

    except requests.exceptions.Timeout:
        return Response({
            'message': 'Payment gateway timeout',
            'payment_id': payment.id,
            'payment_status': payment.status
        }, status=status.HTTP_504_GATEWAY_TIMEOUT)

    except requests.exceptions.ConnectionError:
        return Response({
            'message': 'Unable to connect to payment gateway',
            'payment_id': payment.id
        }, status=status.HTTP_503_SERVICE_UNAVAILABLE)

    # Step 3: Read gateway response
    gateway_data = gateway_response.json()

    # Step 4: Handle successful payment
    if gateway_response.status_code == 200:

        payment.status = 'success'
        payment.transaction_id = gateway_data['transaction_id']
        payment.save(
            update_fields=['status', 'transaction_id', 'updated_at']
        )

        return Response({
            'message': 'Payment successful',
            'payment': PaymentSerializer(payment).data
        }, status=status.HTTP_200_OK)

    # Step 5: Handle invalid payment details
    if gateway_response.status_code == 400:

        payment.status = 'failed'
        payment.save(
            update_fields=['status', 'transaction_id', 'updated_at']
        )

        return Response(
            gateway_data,
            status=status.HTTP_400_BAD_REQUEST
        )

    # Step 6: Handle temporary gateway failure
    return Response({
        'message': 'Payment gateway temporarily unavailable',
        'payment_id': payment.id,
        'gateway_response': gateway_data
    }, status=status.HTTP_503_SERVICE_UNAVAILABLE)