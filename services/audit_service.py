from config import supabase

def log_action(user_id, action):
    supabase.table("audit_log").insert({
        "user_id": user_id,
        "action": action
    }).execute()
