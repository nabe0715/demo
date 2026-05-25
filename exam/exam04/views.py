from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Game
from .forms import GameForm

# Create your views here.
@login_required
def game_list(request):
    keyword = request.GET.get('keyword', '')
    games = Game.objects.all()

    if keyword:
        games = games.filter(title__icontains=keyword)
    
    context = {
        'games': games,
        'keyword': keyword,
        'count': games.count(),
    }

    return render(request, 'exam04/game_list.html', context)

@login_required
def game_detail(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    return render(request, 'exam04/game_detail.html', {'game': game})

@login_required
def game_create(request):
    if request.method == 'POST':
        form = GameForm(request.POST, request.FILES)
        if form.is_valid():
            data = form.cleaned_data
            request.session['game_create_data'] = {
                'title': data['title'],
                'genre': data['genre'],
                'price': str(data['price']),
                'description': data['description'],
            }
            return redirect('exam04:game_create_confirm')
    else:
        saved = request.session.get('game_create_data')
        form = GameForm(initial=saved) if saved else GameForm()
    return render(request, 'exam04/game_form.html', {'form': form})

@login_required
def game_create_confirm(request):
    data = request.session.get('game_create_data')
    if not data:
        return redirect('exam04:game_create')

    if request.method == 'POST':
        Game.objects.create(
            title=data['title'],
            genre=data['genre'],
            price=data['price'],
            description=data.get('description', '')
        )
        request.session.pop('game_create_data', None)
        return redirect('exam04:game_list')
    
    return render(request, 'exam04/game_create_confirm.html', {'game': data, 'mode': 'create'})

@login_required
def game_update(request, game_id):
    game = get_object_or_404(Game, id=game_id)

    if request.method == 'POST':
        form = GameForm(request.POST, request.FILES, instance=game)
        if form.is_valid():
            data = form.cleaned_data
            request.session['game_update_data'] = {
                'game_id': game_id,
                'title': data['title'],
                'genre': data['genre'],
                'price': data['price'],
                'description': data.get('description') or '',
            }
            return redirect('exam04:game_update_confirm', game_id=game_id)
    else:
        saved = request.session.get('game_update_data')
        form = GameForm(initial=saved, instance=game) if saved else GameForm(instance=game)
    return render(request, 'exam04/game_form.html', {'form': form, 'mode': 'update', 'game': game})

@login_required
def game_update_confirm(request, game_id):
    print('SESSION:', request.session.get('game_update_data'))  # ← 追加
    data = request.session.get('game_update_data')
    if not data:
        return redirect('exam04:game_list')
    game_id = data.get('game_id')
    if request.method == 'POST':
        game = get_object_or_404(Game, id=game_id)
        game.title = data['title']
        game.genre = data['genre']
        game.price = data['price']
        game.description = data.get('description', '')
        game.save()
        request.session.pop('game_update_data', None)
        return redirect('exam04:game_detail', game_id=game_id)
    return render(request, 'exam04/game_create_confirm.html', {'game': data, 'mode': 'update'})

@login_required
def game_delete(request, game_id):
    game = get_object_or_404(Game, id=game_id)

    if request.method == 'POST':
        game.delete()
        return render(request, 'exam04/game_list.html', {'games': Game.objects.all()})
    
    return render(request, 'exam04/game_confirm_delete.html', {'game': game})