from django.db import models


class Donation(models.Model):
    donor_name = models.CharField(
        max_length=100
    )

    phone_number = models.CharField(
        max_length=15
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    message = models.TextField(
        blank=True,
        null=True
    )

    mpesa_receipt = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    checkout_request_id = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    merchant_request_id = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    payment_status = models.CharField(
        max_length=50,
        default='Pending'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.donor_name} - KES {self.amount}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)  # Automatically tags the submission time

    class Meta:
        ordering = ['-created_at']  # Newest messages appear first

    def __str__(self):
        return f"Message from {self.name} - {self.subject}"