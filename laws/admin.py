# laws/admin.py
from django.contrib import admin
from legal.models import Law, Category, Jurisdiction
from django.contrib.admin.sites import AlreadyRegistered

admin.site.register([Jurisdiction])

#for model in [Law, Category, Jurisdiction]:
    #try:
        #admin.site.register(model)
    #except AlreadyRegistered:
        #pass
# feedback/admin.py
#from django.contrib import admin

#admin.site.register(FAQ)
