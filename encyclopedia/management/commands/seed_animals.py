from django.core.management.base import BaseCommand
from encyclopedia.models import Animal, Taxonomy
from django.utils.text import slugify
import random

class Command(BaseCommand):
    help = 'Seeds the database with 1000+ procedurally generated animals'

    def handle(self, *args, **kwargs):
        self.stdout.write('Generating massive dataset...')
        
        # 1. Clear existing data
        Animal.objects.all().delete()
        Taxonomy.objects.all().delete()

        # 2. Base Data
        base_animals = [
            "Aardvark", "Albatross", "Alligator", "Alpaca", "Ant", "Anteater", "Antelope", "Ape", "Armadillo", "Donkey",
            "Baboon", "Badger", "Barracuda", "Bat", "Bear", "Beaver", "Bee", "Bison", "Boar", "Buffalo", "Butterfly",
            "Camel", "Capybara", "Caribou", "Cassowary", "Cat", "Caterpillar", "Cattle", "Chamois", "Cheetah", "Chicken",
            "Chimpanzee", "Chinchilla", "Chough", "Clam", "Cobra", "Cockroach", "Cod", "Cormorant", "Coyote", "Crab",
            "Crane", "Crocodile", "Crow", "Curlew", "Deer", "Dinosaur", "Dog", "Dogfish", "Dolphin", "Dotterel", "Dove",
            "Dragonfly", "Duck", "Dugong", "Dunlin", "Eagle", "Echidna", "Eel", "Eland", "Elephant", "Elk", "Emu",
            "Falcon", "Ferret", "Finch", "Fish", "Flamingo", "Fly", "Fox", "Frog", "Gaur", "Gazelle", "Gerbil", "Giraffe",
            "Gnat", "Gnu", "Goat", "Goldfinch", "Goldfish", "Goose", "Gorilla", "Goshawk", "Grasshopper", "Grouse",
            "Guanaco", "Gull", "Hamster", "Hare", "Hawk", "Hedgehog", "Heron", "Herring", "Hippopotamus", "Hornet",
            "Horse", "Human", "Hummingbird", "Hyena", "Ibex", "Ibis", "Jackal", "Jaguar", "Jay", "Jellyfish", "Kangaroo",
            "Kingfisher", "Koala", "Kookabura", "Kouprey", "Kudu", "Lapwing", "Lark", "Lemur", "Leopard", "Lion", "Llama",
            "Lobster", "Locust", "Loris", "Louse", "Lyrebird", "Magpie", "Mallard", "Manatee", "Mandrill", "Mantis",
            "Marten", "Meerkat", "Mink", "Mole", "Mongoose", "Monkey", "Moose", "Mosquito", "Mouse", "Mule", "Narwhal",
            "Newt", "Nightingale", "Octopus", "Okapi", "Opossum", "Oryx", "Ostrich", "Otter", "Owl", "Oyster", "Panther",
            "Parrot", "Partridge", "Peafowl", "Pelican", "Penguin", "Pheasant", "Pig", "Pigeon", "Pony", "Porcupine",
            "Porpoise", "Quail", "Quelea", "Quetzal", "Rabbit", "Raccoon", "Rail", "Ram", "Rat", "Raven", "Red deer",
            "Red panda", "Reindeer", "Rhinoceros", "Rook", "Salamander", "Salmon", "Sand Dollar", "Sandpiper", "Sardine",
            "Scorpion", "Seahorse", "Seal", "Shark", "Sheep", "Shrew", "Skunk", "Snail", "Snake", "Sparrow", "Spider",
            "Spoonbill", "Squid", "Squirrel", "Starling", "Stingray", "Stinkbug", "Stork", "Swallow", "Swan", "Tapir",
            "Tarsier", "Termite", "Tiger", "Toad", "Trout", "Turkey", "Turtle", "Viper", "Vulture", "Wallaby", "Walrus",
            "Wasp", "Weasel", "Whale", "Wildcat", "Wolf", "Wolverine", "Wombat", "Woodcock", "Woodpecker", "Worm", "Wren",
            "Yak", "Zebra"
        ]

        variants = [
            "Common", "Giant", "Pygmy", "Dwarf", "Spotted", "Striped", "Golden", "Silver", "Red", "Blue", "Green",
            "Mountain", "Forest", "Desert", "Arctic", "Tropical", "Northern", "Southern", "Eastern", "Western",
            "Lesser", "Greater", "Royal", "Emperor", "King", "Queen", "Spectacled", "Masked", "Hooded", "Crested"
        ]

        # 3. Taxonomy Mapping (Heuristic)
        taxonomy_map = {
            "Mammalia": ["Lion", "Tiger", "Bear", "Wolf", "Fox", "Cat", "Dog", "Elephant", "Giraffe", "Zebra", "Horse", "Cow", "Sheep", "Goat", "Pig", "Deer", "Elk", "Moose", "Whale", "Dolphin", "Seal", "Walrus", "Bat", "Kangaroo", "Koala", "Opossum", "Wombat", "Monkey", "Ape", "Gorilla", "Chimpanzee", "Human", "Lemur", "Rabbit", "Hare", "Mouse", "Rat", "Squirrel", "Beaver", "Porcupine", "Hamster", "Gerbil", "Guinea pig", "Chinchilla", "Badger", "Otter", "Weasel", "Skunk", "Raccoon", "Panda", "Hyena", "Mongoose", "Meerkat", "Civet", "Genet", "Fossa", "Aardvark", "Anteater", "Armadillo", "Sloth", "Manatee", "Dugong", "Elephant shrew", "Tenrec", "Golden mole", "Hedgehog", "Shrew", "Mole", "Bat", "Colugo", "Tree shrew", "Primate", "Human"],
            "Aves": ["Eagle", "Hawk", "Falcon", "Owl", "Vulture", "Parrot", "Penguin", "Ostrich", "Emu", "Flamingo", "Stork", "Heron", "Crane", "Ibis", "Pelican", "Duck", "Goose", "Swan", "Chicken", "Turkey", "Quail", "Pheasant", "Peacock", "Pigeon", "Dove", "Crow", "Raven", "Magpie", "Jay", "Sparrow", "Finch", "Robin", "Thrush", "Warbler", "Wren", "Swallow", "Martin", "Lark", "Woodpecker", "Kingfisher", "Hummingbird", "Swift", "Cuckoo", "Toucan", "Hornbill", "Albatross", "Petrel", "Shearwater", "Gull", "Tern", "Puffin", "Auk"],
            "Reptilia": ["Crocodile", "Alligator", "Caiman", "Turtle", "Tortoise", "Terrapin", "Snake", "Lizard", "Iguana", "Gecko", "Chameleon", "Monitor", "Skink", "Viper", "Cobra", "Python", "Boa"],
            "Amphibia": ["Frog", "Toad", "Salamander", "Newt", "Caecilian", "Axolotl"],
            "Actinopterygii": ["Fish", "Shark", "Ray", "Eel", "Salmon", "Trout", "Cod", "Herring", "Sardine", "Tuna", "Mackerel", "Bass", "Grouper", "Snapper", "Perch", "Carp", "Catfish", "Goldfish", "Koi", "Guppy", "Tetra", "Angelfish", "Discus", "Cichlid", "Betta", "Gourami", "Loach", "Barb", "Danio", "Rasbora", "Molly", "Platy", "Swordtail", "Seahorse", "Pipefish", "Clownfish"],
            "Insecta": ["Ant", "Bee", "Wasp", "Hornet", "Fly", "Mosquito", "Butterfly", "Moth", "Beetle", "Ladybug", "Cockroach", "Termite", "Grasshopper", "Cricket", "Locust", "Mantis", "Dragonfly", "Damselfly", "Cicada", "Aphid", "Flea", "Louse"],
            "Arachnida": ["Spider", "Scorpion", "Tick", "Mite"],
            "Crustacea": ["Crab", "Lobster", "Crayfish", "Shrimp", "Prawn", "Krill", "Barnacle"],
            "Mollusca": ["Snail", "Slug", "Octopus", "Squid", "Cuttlefish", "Nautilus", "Clam", "Oyster", "Mussel", "Scallop"],
        }
        
        # Invert map for easier lookup
        name_to_class = {}
        for cls, names in taxonomy_map.items():
            for name in names:
                name_to_class[name.lower()] = cls

        generated_count = 0
        target = 1000
        
        # 4. Loop & Generate
        while generated_count < target:
            base_name = random.choice(base_animals)
            variant = random.choice(variants)
            
            common_name = f"{variant} {base_name}"
            # Ensure uniqueness check if needed, but SlugField will enforce it
            # We'll generate a unique slug to be safe
            slug = slugify(common_name)
            if Animal.objects.filter(slug=slug).exists():
                continue

            # Determine taxonomy
            class_name = name_to_class.get(base_name.lower(), "Mammalia") # Default to Mammalia
            
            phylum = "Chordata"
            if class_name in ["Insecta", "Arachnida", "Crustacea"]:
                phylum = "Arthropoda"
            elif class_name == "Mollusca":
                phylum = "Mollusca"
            
            kingdom = "Animalia"

            # Fake characteristics
            weight_val = random.randint(1, 500)
            weight = f"{weight_val} kg" if weight_val > 10 else f"{weight_val * 100} g"
            lifespan = f"{random.randint(2, 80)} years"
            length = f"{random.randint(10, 300)} cm"

            # Image (Unsplash has limits, loremflickr is simpler for bulk)
            # Or use specific unsplash keywords
            image_url = f"https://loremflickr.com/640/360/{base_name.lower()}"

            description = f"The {common_name} is a unique subspecies of the {base_name}, known for its {variant.lower()} coloration and distinct behavior. Found primarily in {random.choice(['Africa', 'Asia', 'South America', 'North America', 'Australia', 'Europe'])}."
            
            statuses = ['LC', 'VU', 'EN', 'CR', 'NT', 'DD']
            status = random.choice(statuses)

            # Create DB Records
            tax = Taxonomy.objects.create(
                kingdom=kingdom,
                phylum=phylum,
                class_name=class_name,
                order="Unknown",
                family="Unknown"
            )

            Animal.objects.create(
                common_name=common_name,
                scientific_name=f"{base_name} {variant.lower()}",
                slug=slug,
                image_url=image_url,
                description=description,
                conservation_status=status,
                characteristics={
                    "weight": weight,
                    "lifespan": lifespan,
                    "length": length
                },
                taxonomy=tax,
                native_range={}
            )
            
            generated_count += 1
            if generated_count % 100 == 0:
                self.stdout.write(f"Generated {generated_count} animals...")

        self.stdout.write(self.style.SUCCESS(f'Successfully seeded {generated_count} animals!'))
