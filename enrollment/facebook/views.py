from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ProfilePictureForm
from .models import FacebookProfile


def profile_view(request):
    profile, _ = FacebookProfile.objects.get_or_create(pk=1)

    if request.method == 'POST':
        form = ProfilePictureForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            previous_picture = profile.profile_picture
            updated_profile = form.save()
            if previous_picture and previous_picture.name != updated_profile.profile_picture.name:
                previous_picture.delete(save=False)
            messages.success(request, 'Your profile picture has been updated.')
            return redirect('facebook-profile')
    else:
        form = ProfilePictureForm(instance=profile)

    return render(
        request,
        'facebook/profile.html',
        {
            'profile': profile,
            'picture_form': form,
        },
    )
