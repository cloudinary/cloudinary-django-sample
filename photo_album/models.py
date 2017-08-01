from django.db import models
from cloudinary.models import CloudinaryField as BaseCloudinaryField

"""
This is the main model in the project. It holds a reference to cloudinary-stored
image and contains some metadata about the image.
"""

class CloudinaryField(BaseCloudinaryField):
    """ Example custom options """
    def upload_options(self, model_instance):
        return {
            'public_id': model_instance.title,
            'unique_filename': False,
            'overwrite': True,
            'resource_type': 'image',
            'tags': ['map', 'market-map'],
            'invalidate': True,
            'quality': 'auto:eco',
        }


class Photo(models.Model):
    ## Misc Django Fields
    create_time = models.DateTimeField(auto_now_add=True)
    title = models.CharField("Title", max_length=200)

    ## Points to a Cloudinary image
    image = CloudinaryField('image')

    """ Informative name for mode """
    def __str__(self):
        try:
            public_id = self.image.public_id
        except AttributeError:
            public_id = ''
        return "Photo <%s:%s>" % (self.title, public_id)
