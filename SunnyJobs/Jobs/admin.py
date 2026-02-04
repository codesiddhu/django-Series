from django.contrib import admin
from Jobs.models import HyderabadJobs
from Jobs.models import BangaloreJobs
from Jobs.models import ChennaiJobs
# Register your models here.
class HyderabadJobsAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'location', 'description','salary','Eligible', 'email', 'phone']
admin.site.register(HyderabadJobs, HyderabadJobsAdmin)

class BangaloreJobsAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'location', 'description','salary','Eligible', 'email', 'phone']
admin.site.register(BangaloreJobs, BangaloreJobsAdmin)

class ChennaiJobsAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'location', 'description','salary','Eligible', 'email', 'phone']
admin.site.register(ChennaiJobs, ChennaiJobsAdmin)