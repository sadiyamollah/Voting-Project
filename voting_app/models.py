from django.db import models
from django.contrib.auth.models import User

class Party(models.Model):
    name = models.CharField(max_length=100)
    votes = models.IntegerField(default=0)

class Vote(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    party = models.ForeignKey(Party, on_delete=models.CASCADE)
