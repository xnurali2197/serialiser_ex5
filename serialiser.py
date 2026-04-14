from django.utils.timezone import now

    def validate(self, data):
        if data.get('published_date') > now().date():
            raise serializers.ValidationError("Future date not allowed")

        if data.get('stock_count') == 0 and data.get('is_bestseller'):
            raise serializers.ValidationError("Out of stock cannot be bestseller")

        return data
