from django.db import models


class guides(models.Model):
    mname = models.CharField(default='', verbose_name='Medicine_Name', max_length=100)
    category = models.CharField(default='', verbose_name='Type', max_length=50)
    unit = models.CharField(max_length=20, default='', verbose_name='Unit')
    unit_price = models.FloatField(default=0.0, verbose_name='Unit_price')
    package_unit = models.CharField(max_length=20, default='', verbose_name='Package_Unit')
    package_price = models.FloatField(default=0.0, verbose_name='Package_price')
    drug = models.CharField(max_length=100, default='', verbose_name='Drug_Name')
    per_unit = models.CharField(max_length=20, default='', verbose_name='per_unit')
    indication = models.TextField(verbose_name='Indication', blank=True, default='')
    contraindication = models.TextField(verbose_name='Containdication', blank=True, default='')
    caution = models.TextField(null=True, blank=True, verbose_name='Caution', default='')
    side_effect = models.TextField(null=True, blank=True, verbose_name='Side-Effect', default='')

    def __str__(self):
        return self.mname
