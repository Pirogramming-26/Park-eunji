from django.shortcuts import get_object_or_404, render
from .models import Director, Review

SORT_FIELDS = {
    'title': 'title',
    'rating': '-rating',
    'running_time': 'running_time',
}


def review_list(request):
    genre = request.GET.get('genre', '')
    sort = request.GET.get('sort', 'title')
    q = request.GET.get('q', '').strip()

    reviews = Review.objects.all()
    if genre:
        reviews = reviews.filter(genre=genre)
    if q:
        reviews = reviews.filter(title__contains=q)
    reviews = reviews.order_by(SORT_FIELDS.get(sort, 'title'))

    context = {
        'reviews': reviews,
        'genres': Review.GENRE_CHOICES,
        'genre': genre,
        'sort': sort,
        'q': q,
    }
    return render(request, 'reviews/review_list.html', context)


def review_detail(request, pk):
    review = get_object_or_404(Review, pk=pk)
    return render(request, 'reviews/review_detail.html', {'review': review})


def director_detail(request, pk):
    director = get_object_or_404(Director, pk=pk)
    reviews = director.reviews.all()
    context = {'director': director, 'reviews': reviews}
    return render(request, 'reviews/director_detail.html', context)
