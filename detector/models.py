
from django.db import models


class PredictionHistory(models.Model):
    dataset_name = models.CharField(max_length=255)
    model_name = models.CharField(max_length=100)

    total_records = models.IntegerField()
    normal_count = models.IntegerField()
    attack_count = models.IntegerField()

    accuracy = models.FloatField()
    precision = models.FloatField()
    recall = models.FloatField()
    f1_score = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.model_name} - {self.dataset_name}"
