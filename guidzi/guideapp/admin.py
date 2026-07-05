from django.contrib import admin
from .import models

# Register your models here.
admin.site.register(models.studentreg)
admin.site.register(models.teacherreg)
admin.site.register(models.Note)
admin.site.register(models.studentfeed)
admin.site.register(models.teacherfeed)
admin.site.register(models.OnlineClass)
admin.site.register(models.Agency)
admin.site.register(models.Job)
admin.site.register(models.JobApplication)
admin.site.register(models.Resumes)
admin.site.register(models.Profile)
#
admin.site.register(models.Quiz)