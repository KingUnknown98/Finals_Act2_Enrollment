from django import forms

from .models import FacebookProfile


class ProfilePictureForm(forms.ModelForm):
    profile_picture = forms.ImageField(
        label='Choose a profile picture',
        help_text='JPG, PNG, or another common image format. Maximum size: 5 MB.',
    )

    class Meta:
        model = FacebookProfile
        fields = ['profile_picture']

    def clean_profile_picture(self):
        image = self.cleaned_data['profile_picture']
        if image.size > 5 * 1024 * 1024:
            raise forms.ValidationError('The image must be 5 MB or smaller.')
        return image