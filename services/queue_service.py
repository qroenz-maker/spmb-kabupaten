from config import supabase

MAX_ACTIVE = 100

def jumlah_active():
    res = supabase.table("access_queue")\
        .select("*")\
        .eq("status","active")\
        .execute()
    return len(res.data)

def masuk_antrian(user_id, jalur):
    priority = 1 if jalur == "Afirmasi" else 2

    supabase.table("access_queue").insert({
        "user_id": user_id,
        "priority": priority,
        "status": "waiting"
    }).execute()
