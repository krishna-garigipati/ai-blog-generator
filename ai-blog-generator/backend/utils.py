import os
import requests
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

def generate_blog(topic, tone="informative", length="medium"):
    """
    Generate a blog post using Groq API
    
    Args:
        topic (str): Blog topic or keywords
        tone (str): Tone of the blog (informative, casual, professional)
        length (str): Length of the blog (short, medium, long)
    
    Returns:
        str: Generated blog content
    """
    
    # Define length parameters
    length_params = {
        "short": "300-500 words",
        "medium": "500-800 words",
        "long": "800-1200 words"
    }
    
    target_length = length_params.get(length, "500-800 words")
    
    # Construct prompt for structured blog generation
    prompt = f"""
Write a complete, well-structured blog post about "{topic}" with the following specifications:
- Tone: {tone}
- Length: Approximately {target_length}
- Structure: Include a compelling title, introduction, body with 2-3 sections, and conclusion
- Use clear headings for each section
- Make the content engaging and informative
- Ensure proper flow between sections

Blog Topic: {topic}
Required Tone: {tone}
Target Length: {target_length}

Please generate the full blog content now:
"""

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "mixtral-8x7b-32768",  # Using Mixtral model via Groq
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.7,
        "max_tokens": 2000
    }
    
    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=data)
        response.raise_for_status()
        
        result = response.json()
        blog_content = result['choices'][0]['message']['content']
        return blog_content.strip()
        
    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {str(e)}")
    except KeyError as e:
        raise Exception(f"Unexpected API response format: {str(e)}")
    except Exception as e:
        raise Exception(f"Blog generation failed: {str(e)}")