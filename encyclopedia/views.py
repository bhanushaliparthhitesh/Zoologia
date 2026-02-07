from django.shortcuts import render, get_object_or_404
from .models import Animal
import random

def home(request):
    # Fetch 6 random animals using DB sample
    all_animals = list(Animal.objects.all())
    animals_data = random.sample(all_animals, min(len(all_animals), 6))
    
    # Calculate Live Stats
    stats = {
        'Mammals': Animal.objects.filter(taxonomy__class_name='Mammalia').count(),
        'Birds': Animal.objects.filter(taxonomy__class_name='Aves').count(),
        'Reptiles': Animal.objects.filter(taxonomy__class_name='Reptilia').count(),
        'Amphibians': Animal.objects.filter(taxonomy__class_name='Amphibia').count(),
        'Mollusks': Animal.objects.filter(taxonomy__phylum='Mollusca').count(),
        'Insects': Animal.objects.filter(taxonomy__class_name='Insecta').count(),
        'Fish': Animal.objects.filter(taxonomy__class_name__in=['Actinopterygii', 'Chondrichthyes', 'Sarcopterygii']).count(),
    }
    
    # Get a random hero image (fallback to static if empty DB)
    hero_animal = Animal.objects.first()
    hero_image = hero_animal.image_url if hero_animal else "https://images.unsplash.com/photo-1474511320723-9a56873867b5?auto=format&fit=crop&q=80"

    return render(request, 'encyclopedia/index.html', {
        'animals': animals_data,
        'stats': stats,
        'hero_image': hero_image
    })

def animal_detail(request, slug):
    animal = get_object_or_404(Animal, slug=slug)
    return render(request, 'encyclopedia/animal_detail.html', {'animal': animal})

def search(request):
    query = request.GET.get('q', '')
    results = []
    if query:
        results = Animal.objects.filter(common_name__icontains=query)
    return render(request, 'encyclopedia/search_results.html', {'results': results, 'query': query})

def browse_by_letter(request, letter):
    animals = Animal.objects.filter(common_name__istartswith=letter)
    return render(request, 'encyclopedia/collection_list.html', {'animals': animals, 'letter': letter})

def red_animals(request):
    return render(request, 'encyclopedia/red_animals.html')
