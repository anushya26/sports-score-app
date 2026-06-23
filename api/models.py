from django.db import models

class Match(models.Model):
    team1=models.CharField(max_length=100)
    team2=models.CharField(max_length=100)
    team1_score=models.IntegerField()
    team2_score=models.IntegerField()
    winner=models.CharField(max_length=100, default="")
    team1_logo=models.ImageField(upload_to='logos/', null=True, blank=True)
    team2_logo=models.ImageField(upload_to='logos/', null=True, blank=True)

    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.team1} vs {self.team2}"