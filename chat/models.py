from django.db import models

class ChatMessage(models.Model):
    CATEGORY_CHOICES = [
        ('human', 'Human Health'),
        ('livestock', 'Livestock Health'),
        ('plant', 'Plant Health'),
    ]
    session_id = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    language = models.CharField(max_length=20, default='amharic')
    user_message = models.TextField()
    ai_response = models.TextField()
    image = models.ImageField(upload_to='uploads/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"{self.category} | {self.language} | {self.created_at.strftime('%Y-%m-%d %H:%M')}"
