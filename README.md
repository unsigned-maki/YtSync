# YtSync

**YtSync** is a self-hosted, lightweight media archiving tool designed to automatically back up online playlists (starting with YouTube) to local storage and keep them continuously synchronized. Never lose track of deleted or hidden videos in your favorite playlists again.

---

## 🌟 Key Features

* **Automated Differential Sync:** Detects deleted or removed remote media and marks them locally without requiring full re-downloads.
* **Granular Format & Codec Control:**
  * **Audio-First Option:** Extract Opus streams for maximum audio quality or AAC for direct compatibility with Apple Music/M4A.
  * **Video Customization:** Configure resolution limits and force preferred codecs (VP9, AV1, H.264/AVC1).
---

## 🚧 Project Status

> **Note:** YtSync is currently in active development. The core backend architecture, domain models, Redis persistence layer, and differential sync engine are complete. The Streamlit Web UI is currently being built.

---

## 🚀 Getting Started (Development)

### Prerequisites
* Python 3.12+
* Redis instance running locally or via Docker

### Quick Start
```bash
# Clone the repository
git clone [https://github.com/unsigned-maki/YtSync.git](https://github.com/unsigned-maki/YtSync.git)
cd YtSync

# Install dependencies
pip install -r requirements.txt