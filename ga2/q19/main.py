import os

from authlib.integrations.starlette_client import OAuth
from fastapi import FastAPI, Request
from starlette.middleware.sessions import SessionMiddleware
import uvicorn

app = FastAPI()

# This allows our app to remember the user across different pages.
app.add_middleware(
    SessionMiddleware,
    secret_key=os.getenv("SESSION_SECRET", "replace-this-local-dev-secret"),
)

CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID", "replace-with-google-client-id")
CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET", "replace-with-google-client-secret")

# Set up OAuth
oauth = OAuth()
oauth.register(
    name='google',
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={
        'scope': 'openid email profile' # We are asking Google for their OpenID and Email
    }
)

# 1. Redirect unauthenticated users to Google's login page
@app.get("/login")
async def login(request: Request):
    # This generates the URL: http://localhost:8000/auth/callback
    redirect_uri = request.url_for('auth_callback')
    return await oauth.google.authorize_redirect(request, redirect_uri)

# 2. Handle the OAuth callback and exchange the code for tokens
@app.get("/auth/callback")
async def auth_callback(request: Request):
    # Google sends the user back here with a special code. Authlib exchanges it for a token.
    token = await oauth.google.authorize_access_token(request)
    
    # 3. Store the returned id_token in session
    request.session['id_token'] = token.get('id_token')
    
    return {"message": "Login successful! Go to http://localhost:8000/id_token to get your token."}

# 4. Expose an /id_token endpoint that returns the raw id_token
@app.get("/id_token")
async def get_id_token(request: Request):
    id_token = request.session.get('id_token')
    if not id_token:
        return {"error": "You are not logged in. Go to /login first."}
    
    return {"id_token": id_token}

if __name__ == '__main__':
    uvicorn.run(app, host="localhost", port=8000)
