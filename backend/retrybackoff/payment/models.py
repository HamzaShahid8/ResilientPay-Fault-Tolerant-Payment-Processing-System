from django.db import models


class Payment(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('success', 'Success'),
        ('failed', 'Failed'),
    ]

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    transaction_id = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Payment {self.id} - {self.status}"
    
class IdempotencyRecord(models.Model):

    key = models.CharField(
        max_length=255,
        unique=True
    )

    payment = models.ForeignKey(
        Payment,
        on_delete=models.CASCADE,
        related_name='idempotency_records'
    )

    created_at = models.DateTimeField(auto_now_add=True)