from rest_framework import serializers


class ConvertRequestSerializer(serializers.Serializer):
    from_currency = serializers.CharField(max_length=10, required=True)
    to_currency = serializers.CharField(max_length=10, required=True)
    amount = serializers.DecimalField(max_digits=10, decimal_places=2, min_value=0.01)


class ConvertResponseSerializer(serializers.Serializer):
    from_currency = serializers.CharField(max_length=10, required=True)
    to_currency = serializers.CharField(max_length=10, required=True)
    rate = serializers.DecimalField(max_digits=10, decimal_places=2)
    original_amount = serializers.DecimalField(max_digits=20, decimal_places=2)
    converted_amount = serializers.DecimalField(max_digits=20, decimal_places=2)

