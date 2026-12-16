
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import GrowthGoal


@login_required
def growth_list(request):
    goals = GrowthGoal.objects.filter(user=request.user)

    total_goals = goals.count()
    completed_goals = goals.filter(status='Completed').count()
    in_progress_goals = goals.filter(status='In Progress').count()

    return render(request, 'growth/growth_list.html', {
        'goals': goals,
        'total_goals': total_goals,
        'completed_goals': completed_goals,
        'in_progress_goals': in_progress_goals,
    })


@login_required
def add_goal(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        category = request.POST.get('category')
        target_date = request.POST.get('target_date') or None

        if title and category in dict(GrowthGoal.CATEGORY_CHOICES):
            GrowthGoal.objects.create(
                user=request.user,
                title=title,
                description=description,
                category=category,
                target_date=target_date
            )

            return redirect('growth_list')

    return render(request, 'growth/add_goal.html', {
        'categories': GrowthGoal.CATEGORY_CHOICES
    })


@login_required
def edit_goal(request, goal_id):
    goal = get_object_or_404(
        GrowthGoal,
        id=goal_id,
        user=request.user
    )

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        category = request.POST.get('category')
        status = request.POST.get('status')
        target_date = request.POST.get('target_date') or None

        if (
            title
            and category in dict(GrowthGoal.CATEGORY_CHOICES)
            and status in dict(GrowthGoal.STATUS_CHOICES)
        ):
            goal.title = title
            goal.description = description
            goal.category = category
            goal.status = status
            goal.target_date = target_date
            goal.save()

            return redirect('growth_list')

    return render(request, 'growth/edit_goal.html', {
        'goal': goal,
        'categories': GrowthGoal.CATEGORY_CHOICES,
        'statuses': GrowthGoal.STATUS_CHOICES
    })


@login_required
def delete_goal(request, goal_id):
    goal = get_object_or_404(
        GrowthGoal,
        id=goal_id,
        user=request.user
    )

    if request.method == 'POST':
        goal.delete()
        return redirect('growth_list')

    return render(request, 'growth/delete_goal.html', {
        'goal': goal
    })
