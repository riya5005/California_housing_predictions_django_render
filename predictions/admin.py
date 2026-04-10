from django.contrib import admin
from .models import HousePrediction

@admin.register(HousePrediction)
class HousePredictionAdmin(admin.ModelAdmin):
    list_display  = ['id', 'med_inc', 'house_age',
                     'latitude', 'longitude',
                     'predicted_price', 'created_at']
    list_filter   = ['house_age']
    ordering      = ['-created_at']