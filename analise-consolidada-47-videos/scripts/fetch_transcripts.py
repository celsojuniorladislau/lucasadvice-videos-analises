import os
import json
import subprocess
import re
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
RAW_VTT_DIR = os.path.join(DATA_DIR, "raw_vtt")
CLEAN_DIR = os.path.join(DATA_DIR, "clean_transcripts")

os.makedirs(RAW_VTT_DIR, exist_ok=True)
os.makedirs(CLEAN_DIR, exist_ok=True)

def get_channel_videos():
    print("[1/3] Obtendo lista de vídeos longos do canal...")
    cmd = [
        "/home/celso/.local/bin/yt-dlp",
        "--flat-playlist",
        "-J",
        "https://www.youtube.com/@lucasadvice/videos"
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
    data = json.loads(res.stdout)
    entries = data.get("entries", [])
    videos = []
    for idx, entry in enumerate(entries, 1):
        videos.append({
            "index": idx,
            "id": entry["id"],
            "title": entry.get("title", ""),
            "url": f"https://www.youtube.com/watch?v={entry['id']}",
            "duration": entry.get("duration"),
            "view_count": entry.get("view_count"),
        })
    print(f"Encontrados {len(videos)} vídeos.")
    with open(os.path.join(DATA_DIR, "videos_metadata.json"), "w", encoding="utf-8") as f:
        json.dump(videos, f, ensure_ascii=False, indent=2)
    return videos

def clean_vtt(vtt_path):
    if not os.path.exists(vtt_path):
        return ""
    with open(vtt_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    clean_lines = []
    prev_line = ""
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line.startswith("WEBVTT") or line.startswith("Kind:") or line.startswith("Language:"):
            continue
        if "-->" in line:
            continue
        if line.isdigit():
            continue
        # Remove VTT tags like <00:00:01.000><c> etc
        text = re.sub(r"<[^>]+>", "", line).strip()
        if not text:
            continue
        # Avoid duplicate consecutive lines common in auto-generated captions
        if text != prev_line:
            clean_lines.append(text)
            prev_line = text

    # Join into coherent text
    full_text = " ".join(clean_lines)
    # Deduplicate repeated phrases that auto-subs produce
    full_text = re.sub(r'\s+', ' ', full_text)
    return full_text

def download_sub(video):
    vid = video["id"]
    out_pattern = os.path.join(RAW_VTT_DIR, f"{vid}.%(ext)s")
    expected_vtt = os.path.join(RAW_VTT_DIR, f"{vid}.pt.vtt")
    expected_vtt_orig = os.path.join(RAW_VTT_DIR, f"{vid}.pt-orig.vtt")
    clean_txt_path = os.path.join(CLEAN_DIR, f"{vid}.txt")

    if os.path.exists(clean_txt_path) and os.path.getsize(clean_txt_path) > 100:
        return vid, True, "Já existente"

    cmd = [
        "/home/celso/.local/bin/yt-dlp",
        "--write-auto-sub",
        "--sub-lang", "pt,pt-orig",
        "--sub-format", "vtt",
        "--skip-download",
        "-o", out_pattern,
        video["url"]
    ]
    try:
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        target_vtt = expected_vtt if os.path.exists(expected_vtt) else expected_vtt_orig
        if os.path.exists(target_vtt):
            clean_content = clean_vtt(target_vtt)
            with open(clean_txt_path, "w", encoding="utf-8") as f:
                f.write(f"TITULO: {video['title']}\n")
                f.write(f"URL: {video['url']}\n")
                f.write(f"DURACAO: {video['duration']} segundos\n")
                f.write("="*50 + "\n\n")
                f.write(clean_content)
            return vid, True, f"{len(clean_content)} chars"
        else:
            return vid, False, "Sem legenda pt"
    except Exception as e:
        return vid, False, str(e)

def main():
    videos = get_channel_videos()
    print(f"[2/3] Baixando transcrições em paralelo para {len(videos)} vídeos com 10 threads...")
    
    results = {}
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = {executor.submit(download_sub, v): v for v in videos}
        for future in as_completed(futures):
            v = futures[future]
            vid, success, msg = future.result()
            results[vid] = (success, msg)
            status = "OK" if success else "FALHA"
            print(f"[{status}] {v['title'][:40]}... -> {msg}")
            
    success_count = sum(1 for s, _ in results.values() if s)
    print(f"\n[3/3] Concluído: {success_count}/{len(videos)} transcrições obtidas e limpas.")

if __name__ == "__main__":
    main()
