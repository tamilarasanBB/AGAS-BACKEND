import os
import pickle
import uuid
from datetime import timedelta
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import requests
from django.shortcuts import redirect, render
from django.conf import settings
from django.http import HttpResponse
# import datetime


def gmeet_authorize(request):
    scope = "https://www.googleapis.com/auth/calendar"
    redirect_uri = settings.GOOGLE_REDIRECT_URI
    print('Redirect URI:', redirect_uri)
    return redirect(
        f"https://accounts.google.com/o/oauth2/v2/auth?response_type=code"
        f"&client_id={settings.GOOGLE_CLIENT_ID}"
        f"&redirect_uri={redirect_uri}"
        f"&scope={scope}&access_type=offline&prompt=consent"
    )

def gmeet_callback(request):
    code = request.GET.get('code')
    print('Authorization code:', code)
    if not code:
        return HttpResponse("No code provided.")

    token_url = 'https://oauth2.googleapis.com/token'
    data = {
        'code': code,
        'client_id': settings.GOOGLE_CLIENT_ID,
        'client_secret': settings.GOOGLE_CLIENT_SECRET,
        'redirect_uri': settings.GOOGLE_REDIRECT_URI,
        'grant_type': 'authorization_code'
    }
    r = requests.post(token_url, data=data)
    token_response = r.json()
    print('===token_response===', token_response['access_token'])
    print('=================',token_response.get('refresh_token'))
    request.session['gmeet_access_token'] = token_response['access_token']
    request.session['gmeet_refresh_token'] = token_response.get('refresh_token')
    return HttpResponse("Google Meet OAuth success.")


def refresh_access_token(refresh_token):
    data = {
        'client_id': settings.GOOGLE_CLIENT_ID,
        'client_secret': settings.GOOGLE_CLIENT_SECRET,
        'refresh_token': refresh_token,
        'grant_type': 'refresh_token',
    }
    response = requests.post('https://oauth2.googleapis.com/token', data=data)
    print('===refresh_access_token response===', response.json())
    return response.json().get('access_token')

def create_google_meet_event(summary, description):
    # access_token = request.session.get('gmeet_access_token')
    print('Refresh Token:', refresh_token)
    if not refresh_token:
        return redirect('gmeet_authorize')
    access_token = refresh_access_token(refresh_token)
    print('Access Token:', access_token)
    if not access_token:
        return redirect('gmeet_authorize')

    from datetime import datetime
    now = datetime.now()
    start_time = now + timedelta(minutes=5)
    end_time = start_time + timedelta(minutes=30)

    request_id = f"meet-{uuid.uuid4().hex}"

    event = {
        "summary": summary,
        "start": {"dateTime": start_time.isoformat(), "timeZone": "UTC"},
        "end": {"dateTime": end_time.isoformat(), "timeZone": "UTC"},
        "conferenceData": {
            "createRequest": {
                "requestId": request_id,
                "conferenceSolutionKey": {"type": "hangoutsMeet"}
            }
        }
    }

    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }

    response = requests.post(
        'https://www.googleapis.com/calendar/v3/calendars/primary/events?conferenceDataVersion=1',
        headers=headers,
        json=event
    )
    print('Response status code:', response.status_code)
    print('Response content:', response)
    if response.status_code == 200:
        event_data = response.json()
        print('✅ Event created successfully!', event_data)
        meet_link = event_data.get('hangoutLink')

        print(f'Meet link: {meet_link}')
        return meet_link
    else:
        error = response
        print('===❌ Error creating event:', error)
        return HttpResponse(f"Error creating event: {error}")

    
# SCOPES = ['https://www.googleapis.com/auth/calendar']

# def create_google_meet_event(summary, description):
#     creds = None

#     # Load existing credentials if available
#     if os.path.exists('token.pickle'):
#         with open('token.pickle', 'rb') as token:
#             creds = pickle.load(token)

#     # If no valid creds, do OAuth flow
#     if not creds or not creds.valid:
#         flow = InstalledAppFlow.from_client_secrets_file(
#             'client_secret.json', SCOPES
#         )
#         creds = flow.run_local_server(port=8080)
#         with open('token.pickle', 'wb') as token:
#             pickle.dump(creds, token)

#     service = build('calendar', 'v3', credentials=creds)

#     print('Creating Google Meet event...',creds)
#     print('service Google Meet event...',service)
#     now = datetime.utcnow()
#     start_time = now + timedelta(minutes=5)
#     end_time = start_time + timedelta(minutes=30)

#     request_id = f"meet-{uuid.uuid4().hex}"

#     print('== Creating event with request_id:', request_id)

#     event = {
#         'summary': summary,
#         'description': description,
#         'start': {
#             'dateTime': start_time.isoformat() + 'Z',
#             'timeZone': 'UTC',
#         },
#         'end': {
#             'dateTime': end_time.isoformat() + 'Z',
#             'timeZone': 'UTC',
#         },
#         'conferenceData': {
#             'createRequest': {
#                 'requestId': request_id,
#                 'conferenceSolutionKey': {'type': 'hangoutsMeet'}
#             }
#         },
#     }

#     try:
#         created_event = service.events().insert(
#             calendarId='primary',
#             body=event,
#             conferenceDataVersion=1
#         ).execute()

#         print('✅ Event created successfully!')
#         print(f'Event link: {created_event.get("htmlLink")}')

#         meet_link = None
#         entry_points = created_event.get('conferenceData', {}).get('entryPoints', [])
#         for entry in entry_points:
#             if entry.get('entryPointType') == 'video':
#                 meet_link = entry.get('uri')
#                 break

#         print(f'Meet link: {meet_link}')
#         return meet_link

#     except HttpError as error:
#         print('❌ Google API error:')
#         print(f'Status: {error.resp.status}')
#         print(f'Reason: {error.resp.reason}')
#         print(error)
#         raise


# if __name__ == '__main__':
#     create_google_meet_event(
#         summary='Test Consultation',
#         description='This is a test event with Google Meet link.'
#     )