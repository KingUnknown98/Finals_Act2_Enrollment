from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase

from PIL import Image

from .models import FacebookProfile


class FacebookProfileTests(TestCase):
    def test_profile_is_public_at_the_root_url(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Alex Morgan')
        self.assertContains(response, 'Choose photo')
        self.assertContains(response, '/static/facebook/profile.css')

    def test_profile_picture_upload_is_saved_and_displayed(self):
        image_buffer = BytesIO()
        Image.new('RGB', (32, 32), color='royalblue').save(image_buffer, format='PNG')
        image = SimpleUploadedFile(
            'profile.png',
            image_buffer.getvalue(),
            content_type='image/png',
        )

        with TemporaryDirectory() as media_root:
            with self.settings(MEDIA_ROOT=media_root):
                response = self.client.post(
                    '/',
                    {'profile_picture': image},
                    follow=True,
                )
                profile = FacebookProfile.objects.get(pk=1)

                self.assertEqual(response.status_code, 200)
                self.assertTrue(profile.profile_picture.name.startswith('profile_pictures/'))
                self.assertContains(response, profile.profile_picture.url)
                self.assertTrue(Path(media_root, profile.profile_picture.name).is_file())
                self.assertTrue(profile.profile_picture.url.startswith('/media/'))

    def test_non_image_upload_is_rejected(self):
        response = self.client.post(
            '/',
            {
                'profile_picture': SimpleUploadedFile(
                    'notes.txt',
                    b'this is not an image',
                    content_type='text/plain',
                )
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Upload a valid image')
        self.assertFalse(FacebookProfile.objects.get(pk=1).profile_picture)
