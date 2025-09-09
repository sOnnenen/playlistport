import json
import requests
from secrets import spotify_user_id

class CreateMyPlaylist:
    def __init__(self):
        self.user_id = spotify_user_id

    #get access to youtube account
    def get_yt_client(self):
        pass
    # grab playlist
    def get_yt_playlist(self):
        pass
    
    # create the playlist here
    def create_playlist(self):

        request_body = json.dumps(
            {
                "name": "Playlist from Youtube",
                "description": "Fetched Youtube Playlist",
                "public": True
            }
        )
        query = "https://api.spotify.com/v1/users/{user_id}/playlists".format(self.user_id)
        response = requests.post(
            query,
            data = request_body,
            headers = {
                        "Content-Type": "application/json",
                        "Authorization":"Bearer {}".format()
                       }
        )
        respone_json = respone.json()
        
        return respone_json["id"]


    # search the song on spotify
    def get_spotify_url(self):
        pass
    # add song to spotify playlist
    def add_song_to_spotify_playlist(self):
        pass
    
