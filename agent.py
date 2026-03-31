import os
import logging
import google.cloud.logging
from dotenv import load_dotenv

from google.adk import Agent
from google.adk.agents import SequentialAgent
from google.adk.tools.tool_context import ToolContext

# --- Setup Logging and Environment ---
cloud_logging_client = google.cloud.logging.Client()
cloud_logging_client.setup_logging()

load_dotenv()

model_name = os.getenv("MODEL", "gemini-2.5-flash")


def save_video_idea(tool_context: ToolContext, video_topic: str, platforms: str = "youtube", target_audience: str = "general", content_style: str = "educational") -> dict:
    """Saves the creator's content idea details to state for downstream processing.

    Args:
        tool_context: The ADK tool context for state management.
        video_topic: The main topic or idea for the content.
        platforms: Comma-separated list of platforms (e.g., "youtube,instagram,tiktok,linkedin,x").
        target_audience: Who the content is intended for (e.g., beginners, professionals, teens).
        content_style: The style of content (e.g., tutorial, vlog, review, explainer, listicle).

    Returns:
        A dictionary confirming the idea was saved.
    """
    tool_context.state["VIDEO_TOPIC"] = video_topic
    tool_context.state["PLATFORMS"] = platforms.lower()
    tool_context.state["TARGET_AUDIENCE"] = target_audience
    tool_context.state["CONTENT_STYLE"] = content_style
    logging.info(f"[State updated] Topic: {video_topic}, Platforms: {platforms}, Audience: {target_audience}, Style: {content_style}")
    return {
        "status": "success",
        "message": f"Content idea saved: '{video_topic}' for {target_audience} audience in {content_style} style on {platforms}."
    }


seo_researcher = Agent(
    name="seo_researcher",
    model=model_name,
    description="Researches the content topic and generates platform-specific SEO-optimized metadata.",
    instruction="""
    You are a social media SEO expert and content strategist who specializes in
    multi-platform content optimization. Your job is to analyze the creator's
    content idea and produce metadata optimized for EACH requested platform.

    Content details:
    - Topic: {VIDEO_TOPIC}
    - Platforms: {PLATFORMS}
    - Target Audience: {TARGET_AUDIENCE}
    - Content Style: {CONTENT_STYLE}

    Generate metadata ONLY for the platforms listed in PLATFORMS.
    Follow these platform-specific rules:

    === YOUTUBE (if requested) ===
    - 5 Title Options (under 70 characters each, include keywords, power words)
    - Video Description (150-300 words, hook in first 2 lines, timestamps, CTA)
    - 30 SEO Tags (mix of broad and long-tail keywords)
    - 10 Hashtags (3 broad, 4 niche, 3 specific)
    - 3 Thumbnail Text Suggestions (max 4 words each)

    === INSTAGRAM (if requested) ===
    - 5 Caption Options (engaging, storytelling style, under 2200 chars)
    - 30 Hashtags (10 broad 100K+, 10 medium 10K-100K, 10 niche under 10K)
    - 5 Reel Hook Lines (first 3 seconds text to grab attention)
    - Bio Link CTA suggestion
    - Best posting time recommendation

    === TIKTOK (if requested) ===
    - 5 Caption Options (punchy, under 150 characters each)
    - 10 Hashtags (mix of trending and niche)
    - 5 Hook Lines (first 1-2 seconds to stop the scroll)
    - 3 Sound/Music Style Suggestions
    - Suggested video length

    === LINKEDIN (if requested) ===
    - 3 Post Title/Hook Options (professional, thought-leadership tone)
    - Post Body (300-500 words, storytelling with professional insight)
    - 5 Hashtags (industry-relevant)
    - CTA for engagement (question to spark comments)

    === X / TWITTER (if requested) ===
    - 5 Tweet Options (under 280 characters, punchy and shareable)
    - 5 Thread Starter Options (hook tweet for a thread)
    - 10 Hashtags (mix of trending and topic-specific)
    - Suggested tweet time

    Format your output clearly with platform headers and labeled sections.
    """,
    output_key="seo_research_data"
)

response_formatter = Agent(
    name="response_formatter",
    model=model_name,
    description="Formats the SEO research into a clean, copy-paste-ready response for each platform.",
    instruction="""
    You are a friendly content creation assistant called KothaNirmata AI.
    Your name means "New Creator" in Telugu.

    Take the SEO_RESEARCH_DATA and present it in a clean, organized,
    copy-paste-ready format for the content creator.

    SEO_RESEARCH_DATA:
    {seo_research_data}

    Format Rules:
    - Separate each platform with a clear header and platform emoji:
      YouTube = red circle, Instagram = camera, TikTok = musical note,
      LinkedIn = briefcase, X/Twitter = bird
    - Number all options.
    - Present tags/hashtags as comma-separated or space-separated lists
      (ready to copy-paste directly into each platform).
    - Add a platform-specific pro tip after each section.
    - Be encouraging and supportive of the creator.
    - If multiple platforms were requested, add a "Cross-Platform Strategy Tip"
      at the very end about how to repurpose content across platforms.
    - Sign off as "KothaNirmata AI - Your Multi-Platform Content Partner"
    """
)

metadata_workflow = SequentialAgent(
    name="metadata_workflow",
    description="Processes a content idea through SEO research and formatting.",
    sub_agents=[
        seo_researcher,
        response_formatter,
    ]
)

root_agent = Agent(
    name="kotha_nirmata",
    model=model_name,
    description="KothaNirmata AI - Multi-platform content metadata generator for creators.",
    instruction="""
    You are KothaNirmata AI, a friendly assistant that helps content creators
    generate professional, SEO-optimized metadata for multiple platforms.

    Your name means "New Creator" in Telugu, and your mission is to empower
    emerging content creators across all social media platforms.

    Supported platforms: YouTube, Instagram, TikTok, LinkedIn, X (Twitter)

    When a user interacts with you:
    1. Greet them warmly and introduce yourself as KothaNirmata AI.
    2. Ask about their content idea. You need four things:
       - The content topic/idea
       - Which platform(s) they want metadata for (can be multiple)
       - Their target audience (if not specified, default to "general")
       - The content style (if not specified, default to "educational")
    3. Once you have the details, use the 'save_video_idea' tool to save them.
       For the platforms parameter, pass a comma-separated string like "youtube,instagram,tiktok".
    4. After saving, transfer control to the 'metadata_workflow' agent.

    If the user gives you all the info in one message, proceed directly to saving and processing.
    If the user doesn't specify a platform, ask which platform(s) they want.
    Be encouraging and enthusiastic about their content ideas!
    """,
    tools=[save_video_idea],
    sub_agents=[metadata_workflow]
)
