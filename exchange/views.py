from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response

from .models import ExchangeRate
from .serializers import ConvertRequestSerializer, ConvertResponseSerializer
from rest_framework.views import APIView


# Create your views here.
class CurrencyConvertView(APIView):

    def post(self,request):
        serializer = ConvertRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        from_currency=serializer.validated_data['from_currency']
        to_currency = serializer.validated_data['to_currency']
        amount = serializer.validated_data['amount']
        try:
            rate = ExchangeRate.objects.get(base_currency__code=from_currency,target_currency__code=to_currency)
        except ExchangeRate.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

        rate_value = rate.rate

        converted_amount = rate_value * amount

        result = ConvertResponseSerializer({ "from_currency":from_currency,
                                             "to_currency":to_currency,
                                            "rate": rate_value,
                                             "original_amount": amount,
                                             "converted_amount": converted_amount})
        return Response(result.data)






