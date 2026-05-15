from django.contrib import admin
from .models import Boardgame
from .models import Loan_record
admin.site.register(Boardgame)
admin.site.register(Loan_record)