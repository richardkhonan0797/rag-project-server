import os
from supabase import Client, create_client
from dotenv import load_dotenv

load_dotenv()

supabase_url = os.getenv("SUPABASE_API_URL")
supabase_key = os.getenv("SUPABASE_SECRET_KEY")

if not supabase_url or not supabase_key:
  raise ValueError("SUPABASE_API_URL and SUPABASE_SECRET_KEY must be set in the environment variables.")

supabase: Client = create_client(supabase_url, supabase_key)
