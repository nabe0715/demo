from django.shortcuts import render

# Create your views here.
def game_list(request):
    games = [
        {'name': 'ドラゴンフォース', 'genre': 'RPG', 'price': 7800},
        {'name': 'バトルストライク', 'genre': '格闘', 'price': 6600},
        {'name': 'ワールドクラフター', 'genre': 'サンドボックス', 'price': 3000},
    ]
    return render(request, 'exam03/game_list.html', {'games': games})
