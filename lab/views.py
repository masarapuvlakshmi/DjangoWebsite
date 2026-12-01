from django.shortcuts import render
from django.core.mail import send_mail

def send_email_page(request):

    message_status = ""

    if request.method == "POST":

        recipient = request.POST.get('recipient')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        try:
            send_mail(
                subject,
                message,
                None,
                [recipient],
                fail_silently=False,
            )

            message_status = "Email sent successfully!"

        except Exception as e:
            message_status = "Email sending failed: " + str(e)

    return render(
        request,
        'lab/email.html',
        {'message_status': message_status}
    )

    from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    return render(request, 'lab/home.html')