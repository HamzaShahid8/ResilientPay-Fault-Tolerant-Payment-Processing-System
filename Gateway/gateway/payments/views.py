import time
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import GatewayPaymentSerializer


@api_view(['POST'])
def process_payment(request):

    serializer = GatewayPaymentSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    amount = serializer.validated_data['amount']
    scenario = serializer.validated_data['scenario']

    if scenario == 'failure':
        return Response(
            {'error': 'Payment gateway temporarily unavailable'},
            status=status.HTTP_503_SERVICE_UNAVAILABLE
        )

    if scenario == 'invalid':
        return Response(
            {'error': 'Payment details rejected'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if scenario == 'slow':
        time.sleep(8)

    return Response({
        'message': 'Payment processed successfully',
        'transaction_id': 'TXN-2001',
        'amount': amount
    }, status=status.HTTP_200_OK)