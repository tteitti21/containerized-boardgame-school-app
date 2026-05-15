from django.shortcuts import render, redirect
from .models import Boardgame, Loan_record
from .forms import BoardgameForm, LoanForm, ReviewForm
from django.contrib.auth.decorators import login_required
from django.http import Http404

def index(request):
    return render(request, 'boardgame_app/index.html')

#@login_required
def boardgame(request):
    all_boardgames = Boardgame.objects.filter().order_by('date_added')
    context = {'games': all_boardgames}
    return render(request, 'boardgame_app/games.html', context)

#@login_required
def loan_records(request, game_id):
    boardgame = Boardgame.objects.get(id=game_id)    
    count = 0
    if request.user.is_authenticated:
        for i in Loan_record.objects.filter(is_returned=False, loaned_to=request.user):
            count += 1
    all_loan_records = boardgame.loan_record_set.order_by('date_added')
    context = {'game': boardgame, 'loan_records': all_loan_records, 'count':count}
    return render(request, 'boardgame_app/records.html', context)

@login_required
def new_boardgame(request):
    if request.method != 'POST':
        form = BoardgameForm()
    else:
        form = BoardgameForm(data=request.POST)
        if form.is_valid():
            new_game = form.save(commit=False)
            new_game.is_loaned = False
            new_game.save()
            return redirect('boardgame_app:games')
    context = {'form': form}
    return render(request, 'boardgame_app/new_game.html', context)

@login_required
def edit_boardgame(request, game_id):
    game = Boardgame.objects.get(id=game_id)
    
    if request.method != 'POST':
        form = BoardgameForm(instance=game)
    else:
        form = BoardgameForm(instance=game, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('boardgame_app:games')

    context = {'game': game,'form': form}
    return render(request, 'boardgame_app/edit_boardgame.html', context)

@login_required
def new_record(request, game_id):
    boardgame = Boardgame.objects.get(id=game_id)
    count = 0
    if request.user.is_authenticated:
        for i in Loan_record.objects.filter(is_returned=False, loaned_to=request.user):
            count += 1
    if count >= 3:
        raise Http404
    if request.method != 'POST':
        form = LoanForm()
    else:
        form = LoanForm(data=request.POST)
        if form.is_valid():
            boardgame.is_loaned = True
            boardgame.save()
            new_record = form.save(commit=False)
            new_record.message = f'Loaned for {new_record.message}'
            new_record.boardgame = boardgame
            new_record.loaned_to = request.user
            new_record.is_returned = False
            new_record.save()
            return redirect('boardgame_app:loan_records', game_id=game_id)

    context = {'game': boardgame, 'form': form}
    return render(request, 'boardgame_app/new_record.html', context)

@login_required
def return_game(request, record_id):
    record = Loan_record.objects.get(id=record_id)
    if record.loaned_to != request.user:
        raise Http404
    boardgame = record.boardgame
    boardgame.is_loaned = False
    boardgame.save()
    record.is_returned = True
    record.save()
    if request.method != 'POST':
        form = ReviewForm(instance=record)
    else:
        form = ReviewForm(instance=record, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('boardgame_app:loan_records', game_id=boardgame.id)
    
    context = {'record': record,'game': boardgame,'form': form}
    return render(request, 'boardgame_app/edit_record.html', context)
    
@login_required
def edit_record(request, record_id):
    record = Loan_record.objects.get(id=record_id)
    if record.loaned_to != request.user:
        raise Http404
    game = record.boardgame
    if request.method != 'POST':
        form = ReviewForm(instance=record)
    else:
        form = ReviewForm(instance=record, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('boardgame_app:loan_records', game_id=game.id)

    context = {'record': record,'game': game,'form': form}
    return render(request, 'boardgame_app/edit_record.html', context)

