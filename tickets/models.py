from django.db import models
from uuid import uuid4
from accounts.models import Author


# Create your models here.
class Ticket(models.Model) :
    class StatusChoices(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        DONE = 'DONE', 'Done'
        PARTIAL_DONE = 'PARTIAL_DONE', 'Partial_done'
       
    class CategoryChoices(models.TextChoices):
        UNCLASSIFIED = 'UNCLASSIFIED', 'Unclassified'
    class ClassificationStatus(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        FAILED = 'FAILED', 'Failed'
        SUCCEEDED = 'SUCCEEDED', 'Succeeded'
        

    id= models.UUIDField(primary_key=True, default=uuid4, editable=False)
    title  = models.CharField(max_length=64 )
    description = models.TextField(max_length=250)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=StatusChoices.choices, default=StatusChoices.PENDING)
    predicted_category =models.CharField(max_length=20, choices=CategoryChoices.choices, default=CategoryChoices.UNCLASSIFIED)
    sentiment_label = models.CharField(max_length=30, blank=True, default="")
    classification_status = models.CharField(max_length=20, choices=ClassificationStatus.choices, default=ClassificationStatus.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [models.Index(fields=["status", "created_at"])]

    def __str__(self):
        return self.title
