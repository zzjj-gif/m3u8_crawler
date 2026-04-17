# M3U8 Downloader

## 📌 项目简介

一个基于 Python 的通用 m3u8 视频下载工具，支持流媒体分片（TS）解析与批量下载，并自动合并为完整视频文件（MP4）。

本项目强调通用性与规范性，仅用于学习网络请求、并发下载与视频处理流程。

---

## ✨ 功能特性

* 多线程下载 TS 分片（提升效率）
* 自动解析 m3u8 文件
* TS 文件顺序合并
* 基于 ffmpeg 的无损封装为 MP4
* 轻量级，无复杂依赖

---

## 🖼️ 运行效果展示

### 1️⃣ TS 分片下载效果

![ts下载效果](./images/ts_download.png)



---

## ⚙️ 使用方法

### 1. 克隆项目

```bash
git clone https://github.com/your-username/m3u8-downloader.git
cd m3u8-downloader
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 修改 m3u8 地址

在 `main.py` 中填写你自己的 m3u8 地址：

```python
url = "https://example.com/index.m3u8"
```

### 4. 运行程序

```bash
python main.py
```

---

## 📂 项目结构

```
m3u8-downloader/
│
├── main.py
├── ts/                # ts分片目录（自动生成）
├── images/            # README展示图片
│   ├── ts_download.png
│   ├── ts_files.png
│   ├── merge.png
│   └── output.png
├── README.md
├── requirements.txt
└── .gitignore
```

---

## ⚠️ Disclaimer

This project is for educational purposes only.

* Do NOT use this tool to download copyrighted content without permission
* The author is not responsible for any misuse of this project
* Please comply with local laws and website terms of service

---

## 🚀 技术实现

* Python 网络请求（requests）
* 并发下载（ThreadPoolExecutor）
* 流媒体协议解析（m3u8）
* 文件二进制处理
* ffmpeg 视频封装

---

## 📦 环境依赖

* Python 3.x
* requests
* ffmpeg（需提前安装并加入环境变量）

---

## 📜 License

MIT License
