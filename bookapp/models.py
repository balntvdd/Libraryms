from django.db import models

class BookRecord(models.Model):
    title = models.CharField(max_length=200, verbose_name="Book Title")
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True, verbose_name="ISBN (Unique Identifier)")
    published_date = models.DateField()
    genre = models.CharField(max_length=50)
    date_added = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} by {self.author}"

    class Meta:
        verbose_name = "Book Record"
        verbose_name_plural = "Book Records"
