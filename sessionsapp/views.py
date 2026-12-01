from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    if request.method == 'POST':
        username = request.POST.get('username')

        request.session['username'] = username
        request.session['visited'] = True

        response = render(request, 'home.html', {
            'username': username
        })
        response.set_cookie('username', username)
        return response

    username = request.session.get('username')

    return render(request, 'home.html', {
        'username': username
    })


def logout(request):
    request.session.flush()

    response = HttpResponse(
        """
        <h2>Logged out successfully!</h2>
        <p>Session data cleared.</p>
        <a href="/">Login again</a>
        """
    )

    response.delete_cookie('username')
    return response