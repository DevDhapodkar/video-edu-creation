import os
import pickle
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

# If modifying these scopes, delete the file token.pickle.
SCOPES = ['https://www.googleapis.com/auth/youtube.upload']

class YouTubeEngine:
    def __init__(self, client_secrets_path='client_secrets.json', token_path='token.pickle'):
        self.client_secrets_path = client_secrets_path
        self.token_path = token_path
        self.youtube = self._get_service()

    def _get_service(self):
        creds = None
        # The file token.pickle stores the user's access and refresh tokens
        if os.path.exists(self.token_path):
            with open(self.token_path, 'rb') as token:
                creds = pickle.load(token)
        
        # If there are no (valid) credentials available, let the user log in.
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists(self.client_secrets_path):
                    print(f"ERROR: {self.client_secrets_path} not found. YouTube upload will be skipped.")
                    return None
                
                flow = InstalledAppFlow.from_client_secrets_file(self.client_secrets_path, SCOPES)
                creds = flow.run_local_server(port=0)
            
            # Save the credentials for the next run
            with open(self.token_path, 'wb') as token:
                pickle.dump(creds, token)

        return build('youtube', 'v3', credentials=creds)

    def upload_video(self, file_path, title, description, tags, category_id="27", privacy_status="public", update_progress=None):
        """
        Uploads a video to YouTube.
        category_id "27" is for Education.
        """
        if not self.youtube:
            print("YouTube service not initialized. Skipping upload.")
            return None

        body = {
            'snippet': {
                'title': title,
                'description': description,
                'tags': tags,
                'categoryId': category_id
            },
            'status': {
                'privacyStatus': privacy_status,
                'selfDeclaredMadeForKids': False
            }
        }

        # Call the API's videos.insert method to create and upload the video.
        print(f"  [YouTubeEngine] Starting upload: {file_path}")
        try:
            insert_request = self.youtube.videos().insert(
                part=','.join(body.keys()),
                body=body,
                media_body=MediaFileUpload(file_path, chunksize=1024*1024, resumable=True)
            )

            response = None
            while response is None:
                status, response = insert_request.next_chunk()
                if status:
                    percent = int(status.progress() * 100)
                    print(f"  [YouTubeEngine] Upload Progress: {percent}%")
                    if update_progress:
                        update_progress(f"Uploading to YouTube: {percent}%")
        except Exception as e:
            print(f"  [YouTubeEngine] ERROR during insert/upload: {e}")
            raise e

        print(f"  [YouTubeEngine] SUCCESS! Video ID: {response['id']}")
        return response['id']

    def set_thumbnail(self, video_id, thumbnail_path):
        if not self.youtube:
            return
        
        print(f"Setting thumbnail for video {video_id}: {thumbnail_path}")
        self.youtube.thumbnails().set(
            videoId=video_id,
            media_body=MediaFileUpload(thumbnail_path)
        ).execute()
        print("Thumbnail set successfully!")
