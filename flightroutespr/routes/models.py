from django.db import models

class Airport(models.Model):
    name = models.CharField(max_length=10, unique=True)  
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children')
    position = models.CharField(max_length=5, choices=(('L', 'Left'), ('R', 'Right')), blank=True)
    duration = models.PositiveIntegerField()

    def __str__(self):
        return self.name

class Route(models.Model):
    start = models.ForeignKey(Airport, related_name='routes_start', on_delete=models.CASCADE)
    end = models.ForeignKey(Airport, related_name='routes_end', on_delete=models.CASCADE)
    duration = models.FloatField()  

    def __str__(self):
        return f"{self.start} → {self.end} ({self.duration})"