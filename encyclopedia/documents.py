from mongoengine import Document, EmbeddedDocument, StringField, EmbeddedDocumentField, DictField

class Taxonomy(EmbeddedDocument):
    kingdom = StringField()
    phylum = StringField()
    class_name = StringField()
    order = StringField()
    family = StringField()

class Animal(Document):
    STATUS_CHOICES = (
        ('EX', 'Extinct'),
        ('CR', 'Critically Endangered'),
        ('EN', 'Endangered'),
        ('VU', 'Vulnerable'),
        ('NT', 'Near Threatened'),
        ('LC', 'Least Concern'),
    )

    common_name = StringField(required=True)
    scientific_name = StringField()
    slug = StringField(unique=True)
    image_url = StringField()
    taxonomy = EmbeddedDocumentField(Taxonomy)
    conservation_status = StringField(choices=STATUS_CHOICES)
    characteristics = DictField()
    description = StringField()
    native_range = DictField() # Stores GeoJSON or polygon coordinates

    meta = {
        'indexes': ['slug', 'common_name']
    }

    def __str__(self):
        return self.common_name
