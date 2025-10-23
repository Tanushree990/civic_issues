# # from django.apps import AppConfig


# # class ReportsConfig(AppConfig):
# #     default_auto_field = 'django.db.models.BigAutoField'
# #     name = 'reports'


from django.apps import AppConfig

# class ReportsConfig(AppConfig):
#     default_auto_field = 'django.db.models.BigAutoField'
#     name = 'reports'
    
# In reports/apps.py, comment out the signals import:
class ReportsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'reports'
    
    def ready(self):
        # Comment out for now
        # import reports.signals
        pass    