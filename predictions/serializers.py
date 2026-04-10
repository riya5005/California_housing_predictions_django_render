from rest_framework import serializers
from .models import HousePrediction

class HousePredictionSerializer(serializers.ModelSerializer):
    class Meta:
        model  = HousePrediction
        fields = [
            'id',
            'med_inc', 'house_age', 'ave_rooms', 'ave_bedrms',
            'population', 'ave_occup', 'latitude', 'longitude',
            'predicted_price', 'created_at'
        ]
        read_only_fields = ['predicted_price', 'created_at']

    def validate_med_inc(self, value):
        if value < 0:
            raise serializers.ValidationError("Median income cannot be negative")
        return value

    def validate_population(self, value):
        if value <= 0:
            raise serializers.ValidationError("Population must be positive")
        return value

    def validate_ave_rooms(self, value):
        if value <= 0:
            raise serializers.ValidationError("Average rooms must be positive")
        return value