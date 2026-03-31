# KothaNirmata AI 🎬

<div align="center">

<img src="https://img.shields.io/badge/Google%20ADK-1.14.0-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google ADK"/>
<img src="https://img.shields.io/badge/Gemini%202.5%20Flash-8E75B2?style=for-the-badge&logo=google-gemini&logoColor=white" alt="Gemini"/>
<img src="https://img.shields.io/badge/Vertex%20AI-4285F4?style=for-the-badge&logo=google-cloud&logoColor=white" alt="Vertex AI"/>
<img src="https://img.shields.io/badge/Cloud%20Run-4285F4?style=for-the-badge&logo=google-cloud&logoColor=white" alt="Cloud Run"/>
<img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>

<br/><br/>

> **"కొత్త నిర్మాత"** — *"New Creator" in Telugu*
>
> An AI-powered multi-platform content metadata generator that empowers emerging content creators.

<br/>

[🔗 **Live Demo**](https://kotha-nirmata-ai-306085768912.us-central1.run.app) · [📄 **Documentation**](#how-it-works) · [🚀 **Deploy Your Own**](#deployment)

<br/>

</div>

---

## 🎯 Problem Statement

Emerging content creators struggle to produce professional, SEO-optimized metadata across multiple social platforms. Crafting the right titles, descriptions, tags, and hashtags for each platform is time-consuming and requires expertise in platform-specific algorithms.

**KothaNirmata AI** solves this by transforming a single content idea into platform-optimized metadata — instantly.

---

## ✨ Features

| Platform | What It Generates |
|:--------:|:-----------------|
| <img src="https://img.shields.io/badge/YouTube-FF0000?style=flat-square&logo=youtube&logoColor=white"/> | 5 Title options, Video description with timestamps, 30 SEO tags, 10 Hashtags, Thumbnail text suggestions |
| <img src="https://img.shields.io/badge/Instagram-E4405F?style=flat-square&logo=instagram&logoColor=white"/> | 5 Caption options, 30 Hashtags (broad/medium/niche), 5 Reel hook lines, Bio link CTA, Posting time |
| <img src="https://img.shields.io/badge/TikTok-000000?style=flat-square&logo=tiktok&logoColor=white"/> | 5 Caption options, 10 Hashtags, 5 Hook lines, Sound/music suggestions, Video length recommendation |
| <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white"/> | 3 Post titles, Professional body copy, 5 Hashtags, Engagement CTA |
| <img src="https://img.shields.io/badge/X%2FTwitter-000000?style=flat-square&logo=x&logoColor=white"/> | 5 Tweet options, 5 Thread starters, 10 Hashtags, Posting time suggestion |

---

## 🏗️ Architecture

```
                         ┌──────────────────────────────────┐
                         │        Google Cloud Run           │
                         │     (Serverless, Scale-to-Zero)   │
                         │                                    │
  User ──── HTTP ────▶  │   ┌──────────────────────────┐    │
                         │   │  🤖 root_agent (Greeter)  │    │
                         │   │  Collects content idea    │    │
                         │   │  + save_video_idea tool   │    │
                         │   └────────────┬─────────────┘    │
                         │                │                    │
                         │                ▼                    │
                         │   ┌──────────────────────────┐    │
                         │   │  ⚡ SequentialAgent        │    │
                         │   │  (metadata_workflow)      │    │
                         │   │                            │    │
                         │   │  Step 1: seo_researcher   │    │
                         │   │  ┌────────────────────┐   │    │
                         │   │  │ Gemini 2.5 Flash   │   │    │
                         │   │  │ via Vertex AI      │   │    │
                         │   │  └────────┬───────────┘   │    │
                         │   │           │                │    │
                         │   │  Step 2: response_formatter│   │
                         │   │  ┌────────────────────┐   │    │
                         │   │  │ Clean, copy-paste  │   │    │
                         │   │  │ formatted output   │   │    │
                         │   │  └────────────────────┘   │    │
                         │   └──────────────────────────┘    │
                         └──────────────────────────────────┘
                                          │
                                          ▼
                                   JSON Response
                          (Platform-specific metadata)
```

---

## 🛠️ Tech Stack

<table>
<tr>
<td align="center" width="140">
<img src="https://www.gstatic.com/lamda/images/gemini_sparkle_v002_d4735304ff6292a690b6.svg" width="40" alt="Gemini"/><br/>
<strong>Gemini 2.5 Flash</strong><br/>
<sub>LLM Engine</sub>
</td>
<td align="center" width="140">
<img src="https://fonts.gstatic.com/s/i/productlogos/google_cloud/v8/web-64dp/logo_google_cloud_color_2x_web_64dp.png" width="40" alt="Vertex AI"/><br/>
<strong>Vertex AI</strong><br/>
<sub>AI Platform</sub>
</td>
<td align="center" width="140">
<img src="https://fonts.gstatic.com/s/i/productlogos/google_cloud/v8/web-64dp/logo_google_cloud_color_2x_web_64dp.png" width="40" alt="Cloud Run"/><br/>
<strong>Cloud Run</strong><br/>
<sub>Serverless Hosting</sub>
</td>
<td align="center" width="140">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="40" alt="Python"/><br/>
<strong>Python 3.12</strong><br/>
<sub>Runtime</sub>
</td>
<td align="center" width="140">
<img src="https://www.gstatic.com/lamda/images/gemini_sparkle_v002_d4735304ff6292a690b6.svg" width="40" alt="ADK"/><br/>
<strong>Google ADK</strong><br/>
<sub>Agent Framework</sub>
</td>
</tr>
</table>

---

## 📂 Project Structure

```
kotha_nirmata_agent/
├── 🤖 agent.py            # Multi-agent pipeline (Greeter → Researcher → Formatter)
├── 📦 __init__.py          # Package initializer for ADK discovery
├── 📋 requirements.txt     # Python dependencies
├── 🔒 .env.example         # Environment variables template
├── 🚫 .gitignore           # Git ignore rules
└── 📖 README.md            # This file
```

---

## 🚀 Deployment

### Prerequisites

- Google Cloud Project with billing enabled
- `gcloud` CLI authenticated

### Quick Deploy

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/kotha-nirmata-ai.git
cd kotha-nirmata-ai

# 2. Set your project
gcloud config set project YOUR_PROJECT_ID

# 3. Enable APIs
gcloud services enable run.googleapis.com artifactregistry.googleapis.com \
  cloudbuild.googleapis.com aiplatform.googleapis.com compute.googleapis.com

# 4. Create .env from template
cp .env.example .env
# Edit .env with your project ID

# 5. Create service account
gcloud iam service-accounts create kotha-nirmata-sa \
  --display-name="KothaNirmata AI Service Account"

gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
  --member="serviceAccount:kotha-nirmata-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com" \
  --role="roles/aiplatform.user"

# 6. Deploy
uvx --from google-adk==1.14.0 adk deploy cloud_run \
  --project=YOUR_PROJECT_ID --region=us-central1 \
  --service_name=kotha-nirmata-ai --with_ui .
```

---

## 💡 Usage

### Via Web UI

1. Open the [Live Demo](https://kotha-nirmata-ai-306085768912.us-central1.run.app)
2. Select **kotha_nirmata_agent** from the dropdown
3. Type your content idea, for example:
   - `"I want to create content about AI tools for all platforms"`
   - `"Make a cooking video about South Indian breakfast recipes for YouTube and Instagram"`
   - `"Tech review of the latest iPhone for TikTok"`

### Via API

```bash
# Create a session
curl -X POST "${SERVICE_URL}/apps/kotha_nirmata/users/test_user/sessions" \
  -H "Content-Type: application/json" \
  -d '{"state": {}}'

# Run the agent
curl -X POST "${SERVICE_URL}/run" \
  -H "Content-Type: application/json" \
  -d '{
    "app_name": "kotha_nirmata",
    "user_id": "test_user",
    "session_id": "SESSION_ID",
    "new_message": {
      "role": "user",
      "parts": [{"text": "Generate metadata for a Python tutorial for beginners on YouTube"}]
    }
  }'
```

---

## 📸 Screenshots

<details>
<summary>Click to view agent in action</summary>

### Agent Greeting & Tool Execution
The agent greets the user, saves the video idea using the `save_video_idea` tool, and transfers to the metadata workflow.

### Multi-Platform Output
Generates optimized metadata for YouTube, Instagram, TikTok, LinkedIn, and X/Twitter — all from a single prompt.

### State Management
The State panel shows `VIDEO_TOPIC`, `TARGET_AUDIENCE`, `PLATFORMS`, and `CONTENT_STYLE` being tracked across the agent pipeline.

</details>

---

## 💰 Cost

| Resource | Cost |
|:---------|:-----|
| Cloud Run | **$0** when idle (scale-to-zero) |
| Gemini 2.5 Flash | ~$0.0001 per request |
| Artifact Registry | < $0.10/month |
| **Total for testing** | **< $1** |

---

## 🧹 Cleanup

```bash
gcloud run services delete kotha-nirmata-ai --region=us-central1 --quiet
gcloud iam service-accounts delete kotha-nirmata-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com --quiet
gcloud artifacts repositories delete cloud-run-source-deploy --location=us-central1 --quiet
```

---

## 👤 Author

**Hotragn Pettugani**

---

<div align="center">

*Built with ❤️ using Google ADK, Gemini, and Cloud Run*

<img src="https://img.shields.io/badge/Made%20with-Google%20ADK-4285F4?style=flat-square&logo=google&logoColor=white"/>
<img src="https://img.shields.io/badge/Powered%20by-Gemini-8E75B2?style=flat-square&logo=google-gemini&logoColor=white"/>
<img src="https://img.shields.io/badge/Deployed%20on-Cloud%20Run-4285F4?style=flat-square&logo=google-cloud&logoColor=white"/>

</div>