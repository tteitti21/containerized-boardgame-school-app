from .import views
from django.urls import path

app_name = 'boardgame_app'

urlpatterns = [
    path('', views.index, name='index'),
    path('boardgames/', views.boardgame, name='games'),
    path('loan_records/<int:game_id>/', views.loan_records, name='loan_records'),
    path('new_game/', views.new_boardgame, name='new_game'),
    path('new_record/<int:game_id>/', views.new_record, name='new_record'),
    path('return_game/<int:record_id>/', views.return_game, name='return_game'),
    path('edit_record/<int:record_id>/', views.edit_record, name='edit_record'),
    path('edit_boardgame/<int:game_id>/', views.edit_boardgame, name='edit_boardgame')
]