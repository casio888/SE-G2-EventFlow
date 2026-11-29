from django.contrib import admin
from django.urls import path, include

from events.views import event_agenda

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("base.urls")),
    path("events/agenda/<int:id>/", event_agenda, name="event_agenda"),
    path("veranstaltungen/", include("events.urls")),
    path("einreichung/", include("contribution.urls")),
    path("Authentifizierung/", include("authentication.urls")),
]
