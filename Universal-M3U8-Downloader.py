import os
import requests
from concurrent.futures import ThreadPoolExecutor


class M3U8Downloader:
    def __init__(self, m3u8_url, output_dir="ts", output_file="output.mp4"):
        self.m3u8_url = m3u8_url
        self.base_url = m3u8_url.rsplit("/", 1)[0] + "/"
        self.output_dir = output_dir
        self.output_file = output_file

        self.headers = {
            "User-Agent": "Mozilla/5.0"
        }

        os.makedirs(self.output_dir, exist_ok=True)
        self.ts_list = []

    def fetch_m3u8(self):
        try:
            resp = requests.get(self.m3u8_url, headers=self.headers, timeout=10)
            resp.raise_for_status()
        except Exception as e:
            print("获取 m3u8 失败:", e)
            return

        for line in resp.text.split("\n"):
            if line.endswith(".ts"):
                ts_url = self.base_url + line
                ts_path = os.path.join(self.output_dir, line)
                self.ts_list.append((ts_url, ts_path))

    def download_ts(self, ts_url, ts_path):
        try:
            resp = requests.get(ts_url, headers=self.headers, timeout=10)
            resp.raise_for_status()
            with open(ts_path, "wb") as f:
                f.write(resp.content)
            print("下载成功:", ts_path)
        except Exception as e:
            print("下载失败:", ts_url, e)

    def merge_ts(self):
        temp_file = "temp.ts"

        ts_files = sorted(os.listdir(self.output_dir))

        with open(temp_file, "wb") as out:
            for ts_file in ts_files:
                file_path = os.path.join(self.output_dir, ts_file)
                with open(file_path, "rb") as f:
                    out.write(f.read())

        print("合并完成")

        # 使用 ffmpeg 转封装
        os.system(f'ffmpeg -y -i {temp_file} -c copy {self.output_file}')

    def run(self, max_workers=10):
        self.fetch_m3u8()

        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            for ts_url, ts_path in self.ts_list:
                pool.submit(self.download_ts, ts_url, ts_path)

        self.merge_ts()


if __name__ == "__main__":

    url = "https://example.com/index.m3u8"
    downloader = M3U8Downloader(url)
    downloader.run()