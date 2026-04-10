# predictions/models.py
from django.db import models

class HousePrediction(models.Model):
    med_inc         = models.FloatField()
    house_age       = models.FloatField()
    ave_rooms       = models.FloatField()
    ave_bedrms      = models.FloatField()
    population      = models.FloatField()
    ave_occup       = models.FloatField()
    latitude        = models.FloatField()
    longitude       = models.FloatField()
    predicted_price = models.FloatField()
    created_at      = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediction #{self.id} → {self.predicted_price}"