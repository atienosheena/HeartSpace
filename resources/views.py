from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import RelationshipResource


@login_required
def resource_list(request):
    resources = RelationshipResource.objects.all()

    category = request.GET.get('category')

    if category:
        resources = resources.filter(category=category)

    return render(request, 'resources/resource_list.html', {
        'resources': resources,
        'categories': RelationshipResource.CATEGORY_CHOICES,
        'selected_category': category,
    })


@login_required
def resource_detail(request, resource_id):
    resource = get_object_or_404(
        RelationshipResource,
        id=resource_id
    )

    return render(request, 'resources/resource_detail.html', {
        'resource': resource
    })