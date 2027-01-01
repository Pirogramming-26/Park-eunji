from django.contrib.auth.decorators import login_required
from django.db.models import Count, F, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import DevToolForm, IdeaForm
from .models import DevTool, Idea, IdeaStar

SORT_FIELDS = {
    'latest': '-pk',
    'oldest': 'pk',
    'name': 'title',
    'star': '-star_count',
}


def idea_list(request):
    sort = request.GET.get('sort', 'latest')
    q = request.GET.get('q', '').strip()
    ideas = Idea.objects.annotate(star_count=Count('stars'))
    if q:
        ideas = ideas.filter(Q(title__icontains=q) | Q(devtool__name__icontains=q))
    ideas = ideas.order_by(SORT_FIELDS.get(sort, '-pk'), '-pk')
    starred_ids = []
    if request.user.is_authenticated:
        starred_ids = request.user.stars.values_list('idea_id', flat=True)
    context = {'ideas': ideas, 'starred_ids': starred_ids, 'sort': sort, 'q': q}
    return render(request, 'ideas/idea_list.html', context)


def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    starred = False
    if request.user.is_authenticated:
        starred = request.user.stars.filter(idea=idea).exists()
    return render(request, 'ideas/idea_detail.html', {'idea': idea, 'starred': starred})


@login_required
def idea_create(request):
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES)
        if form.is_valid():
            idea = form.save()
            return redirect('idea_detail', pk=idea.pk)
    else:
        form = IdeaForm()
    return render(request, 'ideas/idea_form.html', {'form': form})


@login_required
def idea_update(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES, instance=idea)
        if form.is_valid():
            form.save()
            return redirect('idea_detail', pk=idea.pk)
    else:
        form = IdeaForm(instance=idea)
    return render(request, 'ideas/idea_form.html', {'form': form, 'idea': idea})


@login_required
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        idea.delete()
        return redirect('idea_list')
    return redirect('idea_detail', pk=idea.pk)


@login_required
@require_POST
def idea_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    star, created = IdeaStar.objects.get_or_create(user=request.user, idea=idea)
    if not created:
        star.delete()
    return JsonResponse({'starred': created})


@login_required
@require_POST
def idea_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.POST.get('action') == 'up':
        Idea.objects.filter(pk=pk).update(interest=F('interest') + 1)
    elif request.POST.get('action') == 'down':
        Idea.objects.filter(pk=pk, interest__gt=0).update(interest=F('interest') - 1)
    idea.refresh_from_db()
    return JsonResponse({'interest': idea.interest})


def devtool_list(request):
    devtools = DevTool.objects.all()
    return render(request, 'ideas/devtool_list.html', {'devtools': devtools})


def devtool_detail(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    return render(request, 'ideas/devtool_detail.html', {'devtool': devtool})


@login_required
def devtool_create(request):
    if request.method == 'POST':
        form = DevToolForm(request.POST)
        if form.is_valid():
            devtool = form.save()
            return redirect('devtool_detail', pk=devtool.pk)
    else:
        form = DevToolForm()
    return render(request, 'ideas/devtool_form.html', {'form': form})


@login_required
def devtool_update(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    if request.method == 'POST':
        form = DevToolForm(request.POST, instance=devtool)
        if form.is_valid():
            form.save()
            return redirect('devtool_detail', pk=devtool.pk)
    else:
        form = DevToolForm(instance=devtool)
    return render(request, 'ideas/devtool_form.html', {'form': form, 'devtool': devtool})


@login_required
def devtool_delete(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    if request.method == 'POST':
        devtool.delete()
        return redirect('devtool_list')
    return redirect('devtool_detail', pk=devtool.pk)
