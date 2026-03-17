
from django.urls import path
from . import views

urlpatterns = [
    path('',views.createbook),
    # path('bookview/',views.bookview),
    path('detailsview/<int:book_id>/',views.detailsview,name='view'),
    path('updatebook/<int:book_id>/',views.updatebook,name='update'),
    path('deleteview/<int:book_id>/',views.deleteview,name='delete'),
]