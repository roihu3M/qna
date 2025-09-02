from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import RedirectView
import publish_question.urls, publish_answer.urls, auth.urls

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/questions/?page=1')),
    path('questions/', include(publish_question.urls.urlpatterns)),
    path('answers/', include(publish_answer.urls.urlpatterns)),

]

urlpatterns += auth.urls.urlpatterns
