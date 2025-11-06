from django.urls import path
from .views import (
    ContactListView,
    ContactAjaxDatatableView,
    ContactCreateView,
    ContactUpdateView,
    ContactDeleteView
)

urlpatterns = [
    path('', ContactListView.as_view(), name='contact-list'),
    path('ajax/contacts/', ContactAjaxDatatableView.as_view(), name='contact-list-ajax'),
    path('create/', ContactCreateView.as_view(), name='contact-create'),
    path('<int:pk>/update/', ContactUpdateView.as_view(), name='contact-update'),
    path('<int:pk>/delete/', ContactDeleteView.as_view(), name='contact-delete'),
]
