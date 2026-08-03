from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(('User_Master.urls', 'user'), namespace='user')),
    path('chemist/', include(('Chemist_Master.urls', 'chemist'), namespace='chemist')),
    path('guide/', include(('guide.urls', 'guide'), namespace='guide')),
    path('med/', include(('med.urls', 'med'), namespace='med')),
    path('doctor/', include(('Doctor_Master.urls', 'doctor'), namespace='doctor')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
