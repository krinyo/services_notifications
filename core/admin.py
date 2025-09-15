from django.contrib import admin

from .models import Order

admin.site.register(Order)

from .models import CDEKSettings, RussianPostSettings, BoxberrySettings

admin.site.register(CDEKSettings)
admin.site.register(RussianPostSettings)
admin.site.register(BoxberrySettings)

