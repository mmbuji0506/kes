from django.urls import path

from .views import (
    AnalyticsSummaryView,
    BusinessListView,
    CsrfTokenView,
    CurrentUserView,
    CsvPreviewView,
    HealthView,
    ImportDetailView,
    ImportListCreateView,
    LoginView,
    LogoutView,
    RegisterView,
)

urlpatterns = [
    path("health/", HealthView.as_view(), name="health"),
    path("auth/csrf/", CsrfTokenView.as_view(), name="csrf-token"),
    path("auth/register/", RegisterView.as_view(), name="register"),
    path("auth/login/", LoginView.as_view(), name="login"),
    path("auth/logout/", LogoutView.as_view(), name="logout"),
    path("auth/me/", CurrentUserView.as_view(), name="current-user"),
    path("businesses/", BusinessListView.as_view(), name="business-list"),
    path("imports/preview/", CsvPreviewView.as_view(), name="import-preview"),
    path("imports/", ImportListCreateView.as_view(), name="import-list-create"),
    path("imports/<uuid:batch_id>/", ImportDetailView.as_view(), name="import-detail"),
    path("analytics/summary/", AnalyticsSummaryView.as_view(), name="analytics-summary"),
]
