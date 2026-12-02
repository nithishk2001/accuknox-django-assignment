from django.db import models


class Item(models.Model):
    name = models.CharField(max_length=50)


class Log(models.Model):
    message = models.CharField(max_length=100)
