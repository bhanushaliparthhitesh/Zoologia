import os
import requests
from django.core.management.base import BaseCommand
from django.conf import settings
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

class Command(BaseCommand):
    help = 'Generates or downloads hero assets for the carousel'

    def handle(self, *args, **options):
        # Define target directory
        static_dir = os.path.join(settings.BASE_DIR, 'encyclopedia', 'static', 'images', 'hero')
        os.makedirs(static_dir, exist_ok=True)

        animals = [
            {"name": "Eagle", "url": "https://pngimg.com/d/eagle_PNG1225.png"},
            {"name": "Lion", "url": "https://pngimg.com/d/lion_PNG23267.png"},
            {"name": "Frog", "url": "https://pngimg.com/d/frog_PNG3759.png"},
            {"name": "Lizard", "url": "https://pngimg.com/d/lizard_PNG45265.png"}, # Guessed URL, will fallback
            {"name": "Shark", "url": "https://pngimg.com/d/shark_PNG13485.png"}, # Guessed URL, will fallback
        ]

        # Font for fallback text
        try:
            font = ImageFont.truetype("arial.ttf", 60)
        except IOError:
            font = ImageFont.load_default()

        for animal in animals:
            file_name = f"{animal['name'].lower()}.png"
            file_path = os.path.join(static_dir, file_name)
            
            if os.path.exists(file_path):
                self.stdout.write(self.style.SUCCESS(f"Asset already exists: {file_name}"))
                continue

            self.stdout.write(f"Processing {animal['name']}...")
            
            try:
                # Try downloading
                headers = {'User-Agent': 'Mozilla/5.0'}
                response = requests.get(animal['url'], headers=headers, timeout=10)
                if response.status_code == 200:
                    with open(file_path, 'wb') as f:
                        f.write(response.content)
                    self.stdout.write(self.style.SUCCESS(f"Downloaded {file_name}"))
                else:
                    raise Exception(f"Status code {response.status_code}")
            except Exception as e:
                self.stdout.write(self.style.WARNING(f"Download failed for {animal['name']}: {e}. Generating fallback."))
                # Generate Fallback
                img = Image.new('RGBA', (800, 800), (255, 255, 255, 0)) # Fully transparent
                draw = ImageDraw.Draw(img)
                # Draw a placeholder shape if no image
                # Just draw text
                draw.text((400, 400), animal['name'], fill="white", font=font, anchor="mm")
                
                img.save(file_path, "PNG")
                self.stdout.write(self.style.SUCCESS(f"Generated fallback for {file_name}"))

        self.stdout.write(self.style.SUCCESS("All hero assets processed."))
