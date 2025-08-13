from django.db import models

class Bill(models.Model):
    BILL_TYPE_CHOICES = [
        ('Electricity', 'Electricity'),
        ('Water', 'Water'),
    ]

    bill_type = models.CharField(max_length=20, choices=BILL_TYPE_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    month = models.CharField(max_length=20)
    year = models.IntegerField()
    notes = models.TextField(blank=True, null=True)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.bill_type} - {self.month} {self.year}"
