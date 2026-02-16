import pandas as pd
from config import supabase

def hitung_kuota(total):
    return {
        "Domisili": int(total * 0.50),
        "Afirmasi": int(total * 0.15),
        "Prestasi": int(total * 0.30),
        "Mutasi": int(total * 0.05)
    }

def jalankan_seleksi(school_id):

    data = supabase.table("applications")\
        .select("*")\
        .eq("school_id", school_id)\
        .execute().data

    if not data:
        return "Belum ada data"

    df = pd.DataFrame(data)

    total_kuota = supabase.table("schools")\
        .select("kuota")\
        .eq("id", school_id)\
        .execute().data[0]["kuota"]

    kuota = hitung_kuota(total_kuota)
    hasil_final = []

    for jalur in kuota:
        subset = df[df["jalur"] == jalur]

        if jalur == "Domisili":
            subset = subset.sort_values("jarak")

        if jalur == "Prestasi":
            subset = subset.sort_values("nilai", ascending=False)

        subset["ranking"] = range(1, len(subset)+1)
        subset["lolos"] = subset["ranking"] <= kuota[jalur]

        hasil_final.append(subset)

    final_df = pd.concat(hasil_final)

    for _, row in final_df.iterrows():
        supabase.table("applications")\
            .update({
                "ranking": int(row["ranking"]),
                "lolos": bool(row["lolos"])
            })\
            .eq("id", row["id"])\
            .execute()

    return "Seleksi Selesai"
