from instagram_utils import get_instagram_account_id

ACCESS_TOKEN = "IGAH5jGSCoc9ZABZAGFRUU91X2ZAvQTBaV2pMTE9IX2tIZATVZAcFVtVl9PeUpDd083ajdQdE1vekV0eHNDZAVgxR3FkejZAUTFY5TEFJU1lKV0FkazNjNG92bVJyaHhQeXVtVlVGTjFtdmQ0RVkxX296MVJIb3RGTWJqa3c2VVh1YURRdwZDZD"

def verify():
    print("Verifying Instagram Access Token...")
    try:
        ig_id = get_instagram_account_id(ACCESS_TOKEN)
        print(f"Success! Instagram Business Account ID: {ig_id}")
    except Exception as e:
        print(f"Verification failed: {e}")

if __name__ == "__main__":
    verify()
