from django.db import models

class Feedback(models.Model):
    name = models.CharField(max_length=100,verbose_name="Name")
    email = models.EmailField(verbose_name="Email")
    message = models.TextField(verbose_name="Message")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Alınma zamanı")

    class Meta:
        verbose_name = "Geri bildirim"
        verbose_name_plural = "Geri bildirimler"

    def __str__(self):
        return f'{self.name} - {self.created_at}'