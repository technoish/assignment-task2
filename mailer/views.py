from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import send_mail
from django.conf import settings

@api_view(['POST'])
def send_email_api(request):
    receiver_email = request.data.get('receiver_email')
    subject = request.data.get('subject')
    body_text = request.data.get('body_text')

    if not receiver_email or not subject or not body_text:
        return Response(
            {"message": "Missing required fields"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        send_mail(
            subject,
            body_text,
            settings.DEFAULT_FROM_EMAIL,  
            [receiver_email],
            fail_silently=False,
        )
        return Response({"message": "Email sent successfully!"}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({"message": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
