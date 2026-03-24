import requests
import json
import time

GRAPH_API_URL = "https://graph.facebook.com/v20.0"

def get_instagram_account_id(access_token):
    """
    Fetches the Instagram Business Account ID associated with the provided access token.
    """
    # Step 1: Get the Facebook Pages managed by the user
    url = f"{GRAPH_API_URL}/me/accounts"
    params = {'access_token': access_token}
    
    response = requests.get(url, params=params)
    data = response.json()
    
    if 'error' in data:
        raise Exception(f"Error fetching FB pages: {data['error'].get('message')}")
    
    pages = data.get('data', [])
    if not pages:
        raise Exception("No Facebook Pages found for this account. Ensure your IG account is linked to a FB Page.")
    
    # Step 2: For each page, find the linked Instagram Business Account
    for page in pages:
        page_id = page['id']
        ig_url = f"{GRAPH_API_URL}/{page_id}"
        ig_params = {
            'fields': 'instagram_business_account',
            'access_token': access_token
        }
        ig_response = requests.get(ig_url, params=ig_params)
        ig_data = ig_response.json()
        
        if 'instagram_business_account' in ig_data:
            return ig_data['instagram_business_account']['id']
            
    raise Exception("No Instagram Business Account linked to the found Facebook Pages.")

def create_media_container(access_token, ig_user_id, image_url, caption):
    """
    Creates a media container for an image.
    """
    url = f"{GRAPH_API_URL}/{ig_user_id}/media"
    params = {
        'image_url': image_url,
        'caption': caption,
        'access_token': access_token
    }
    
    response = requests.post(url, params=params)
    data = response.json()
    
    if 'error' in data:
        raise Exception(f"Error creating media container: {data['error'].get('message')}")
    
    return data['id']

def publish_media(access_token, ig_user_id, creation_id):
    """
    Publishes the media container.
    """
    url = f"{GRAPH_API_URL}/{ig_user_id}/media_publish"
    params = {
        'creation_id': creation_id,
        'access_token': access_token
    }
    
    response = requests.post(url, params=params)
    data = response.json()
    
    if 'error' in data:
        raise Exception(f"Error publishing media: {data['error'].get('message')}")
    
    return data['id']

def check_media_status(access_token, container_id):
    """
    Checks the status of the media container (useful for videos or large images).
    """
    url = f"{GRAPH_API_URL}/{container_id}"
    params = {
        'fields': 'status_code',
        'access_token': access_token
    }
    
    while True:
        response = requests.get(url, params=params)
        data = response.json()
        status = data.get('status_code')
        
        if status == 'FINISHED':
            return True
        elif status == 'ERROR':
            raise Exception(f"Media processing failed: {data.get('error_message')}")
            
        time.sleep(5)

def auto_publish_image(access_token, image_url, caption):
    """
    One-stop function to fetch IG ID and publish an image.
    Returns (success, result) where result is post_id or error_message.
    """
    try:
        ig_id = get_instagram_account_id(access_token)
        print(f"Found Instagram Business Account ID: {ig_id}")
        
        container_id = create_media_container(access_token, ig_id, image_url, caption)
        print(f"Media container created: {container_id}")
        
        publish_id = publish_media(access_token, ig_id, container_id)
        print(f"Successfully published! Post ID: {publish_id}")
        
        return True, publish_id
    except Exception as e:
        error_msg = str(e)
        print(f"Publishing failed: {error_msg}")
        return False, error_msg
