import os

from dotenv import load_dotenv
from supabase import create_client, Client

# Load environment variables
load_dotenv()

# Retrieve Supabase credentials
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_PUBLISHABLE_KEY")

# Check whether credentials are available
if not url or not key:
    raise ValueError("Supabase credentials are missing!")

# Create Supabase client
supabase: Client = create_client(url, key)