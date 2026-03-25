import os
import requests

# Thay thế bằng API KEY thật của bạn từ Pixabay
API_KEY = "55174600-6d25c8d013b2bf65b5ba1f124"
CATEGORY = "animals"
MIN_DURATION = 10
DOWNLOAD_DIR = "animal_videos"
MAX_RESULTS = 50 # Số lượng kết quả mốn lấy 

def download_video(url, filename):
    """Hàm tải video về máy tính"""
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        with open(filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"✅ Đã tải thành công: {filename}")
    except Exception as e:
        print(f"❌ Lỗi khi tải {url}: {e}")

def main():
    if API_KEY == "YOUR_API_KEY_HERE":
        print("Vui lòng thay thế API_KEY bằng key của bạn từ Pixabay.")
        return

    # Tạo thư mục chứa video nếu chưa có
    if not os.path.exists(DOWNLOAD_DIR):
        os.makedirs(DOWNLOAD_DIR)

    api_url = "https://pixabay.com/api/videos/"
    params = {
        "key": API_KEY,
        "category": CATEGORY,
        "per_page": MAX_RESULTS,
        "safesearch": "true" # Bật chế độ tìm kiếm an toàn
    }

    print(f"🔎 Đang tìm kiếm video danh mục '{CATEGORY}'...")
    try:
        response = requests.get(api_url, params=params)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"❌ Lỗi khi gọi API: {e}")
        return

    data = response.json()
    hits = data.get("hits", [])

    if not hits:
        print("Không tìm thấy video nào!")
        return

    print(f"Đã tìm thấy {len(hits)} kết quả. Đang lọc video có thời lượng lớn hơn {MIN_DURATION} giây...")
    
    download_count = 0
    for hit in hits:
        duration = hit.get("duration", 0)
        
        # Chỉ lấy các video có thời lượng > 10s
        if duration > MIN_DURATION:
            video_id = hit.get("id")
            videos_info = hit.get("videos", {})
            video_url = None
            
            # Ưu tiên lấy chất lượng trung bình (medium) để cân bằng tốc độ, có thể thay đổi sang large hoặc small
            if "medium" in videos_info and videos_info["medium"].get("url"):
                video_url = videos_info["medium"]["url"]
            elif "large" in videos_info and videos_info["large"].get("url"):
                video_url = videos_info["large"]["url"]
            elif "small" in videos_info and videos_info["small"].get("url"):
                video_url = videos_info["small"]["url"]

            if video_url:
                print(f"⏳ Đang tải video ID {video_id} (Thời lượng: {duration}s)...")
                filename = os.path.join(DOWNLOAD_DIR, f"pixabay_{video_id}_{duration}s.mp4")
                download_video(video_url, filename)
                download_count += 1
            
    print(f"\n🎉 Hoàn tất! Đã tải về {download_count} video phù hợp.")

if __name__ == "__main__":
    main()
