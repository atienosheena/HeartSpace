
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import JournalEntry


@login_required
def journal_list(request):
    entries = JournalEntry.objects.filter(user=request.user)

    return render(request, 'journal/journal_list.html', {
        'entries': entries
    })


@login_required
def create_entry(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        situation = request.POST.get('situation')
        feelings = request.POST.get('feelings')
        possible_solution = request.POST.get('possible_solution')
        action_taken = request.POST.get('action_taken')
        outcome = request.POST.get('outcome')

        if title and situation and feelings:
            JournalEntry.objects.create(
                user=request.user,
                title=title,
                situation=situation,
                feelings=feelings,
                possible_solution=possible_solution,
                action_taken=action_taken,
                outcome=outcome
            )

            return redirect('journal_list')

    return render(request, 'journal/create_entry.html')


@login_required
def edit_entry(request, entry_id):
    entry = get_object_or_404(
        JournalEntry,
        id=entry_id,
        user=request.user
    )

    if request.method == 'POST':
        entry.title = request.POST.get('title')
        entry.situation = request.POST.get('situation')
        entry.feelings = request.POST.get('feelings')
        entry.possible_solution = request.POST.get('possible_solution')
        entry.action_taken = request.POST.get('action_taken')
        entry.outcome = request.POST.get('outcome')

        if entry.title and entry.situation and entry.feelings:
            entry.save()
            return redirect('journal_list')

    return render(request, 'journal/edit_entry.html', {
        'entry': entry
    })


@login_required
def delete_entry(request, entry_id):
    entry = get_object_or_404(
        JournalEntry,
        id=entry_id,
        user=request.user
    )

    if request.method == 'POST':
        entry.delete()
        return redirect('journal_list')

    return render(request, 'journal/delete_entry.html', {
        'entry': entry
    })
