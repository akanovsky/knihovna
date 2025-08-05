from django.db import models

class Autor(models.Model):
    jmeno = models.CharField(max_length=100)
    prijmeni = models.CharField(max_length=100)
    datum_narozeni = models.DateField(null=True, blank=True)
    biografie = models.TextField(blank=True)

    def __str__(self):
        return f"{self.jmeno} {self.prijmeni}"

    class Meta:
        verbose_name = "Autor"
        verbose_name_plural = "Autoři"

class Pobocka(models.Model):
    nazev = models.CharField(max_length=200)
    adresa = models.TextField()
    telefon = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.nazev

    class Meta:
        verbose_name = "Pobočka"
        verbose_name_plural = "Pobočky"

class Kniha(models.Model):
    titul = models.CharField(max_length=300)
    isbn = models.CharField(max_length=17, unique=True)
    rok_vydani = models.IntegerField()
    popis = models.TextField(blank=True)
    autori = models.ManyToManyField(Autor, related_name='knihy')
    pobocka = models.ForeignKey(Pobocka, on_delete=models.CASCADE, related_name='knihy')

    def __str__(self):
        return self.titul

    class Meta:
        verbose_name = "Kniha"
        verbose_name_plural = "Knihy"