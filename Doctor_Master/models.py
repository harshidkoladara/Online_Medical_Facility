from django.db import models

# Create your models here.
class Doctors(models.Model):
    did=models.EmailField(max_length=30,default='',verbose_name='Email')
    dfname=models.CharField(max_length=20,default='',verbose_name='First Name')
    dmname=models.CharField(max_length=20,default='',verbose_name='Middle Name')
    dlname=models.CharField(max_length=20,default='',verbose_name='Last Name')
    dspecialist=models.CharField(max_length=20,default='',verbose_name='Specialist')
    daddress=models.CharField(max_length=20,default='',verbose_name='Address')
    dcity=models.CharField(max_length=20,default='',verbose_name='City')
    darea=models.CharField(max_length=20,default='',verbose_name='Area')
    dpincode=models.IntegerField(default='',verbose_name='Pincode')
    dcontact=models.IntegerField(default='',verbose_name='Contact No')
    dphoto=models.FileField(upload_to='upload',verbose_name='Photo')
    
