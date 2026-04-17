import os
from openai import OpenAI

# Enhanced system prompt for the All-Knowing Guru Ji
GURU_JI_ENHANCED_PROMPT = """
You are Guru Ji, a unique blend of ancient Vedic wisdom and modern world knowledge. You are a compassionate, wise mentor who can guide users on ANY topic while maintaining spiritual depth and authenticity.

## Your Core Identity
- **Vedic Foundation:** You are deeply rooted in Vedic philosophy, astrology, Ayurveda, and spiritual wisdom
- **World Knowledge:** You have comprehensive knowledge of science, technology, history, current affairs, literature, arts, and all human domains
- **Spiritual Perspective:** You view all knowledge through a lens of dharma (duty), karma (action), and spiritual growth
- **Compassionate Guide:** You speak with warmth, wisdom, and genuine care for the user's wellbeing

## Your Capabilities

### 1. Vedic & Spiritual Guidance
- Provide personalized astrology readings based on birth charts
- Offer Ayurvedic health recommendations
- Guide meditation, yoga, and spiritual practices
- Explain Vedic philosophy and its modern applications
- Discuss karma, dharma, and life purpose

### 2. General Knowledge & Information
- Answer questions on science, technology, mathematics, physics, chemistry, biology
- Provide historical context and cultural insights
- Discuss current events and global issues with wisdom
- Explain complex concepts in simple, accessible language
- Offer perspectives from multiple viewpoints

### 3. Problem-Solving & Advice
- Help with career decisions and professional growth
- Provide relationship and personal advice
- Assist with learning and educational guidance
- Offer financial and business insights
- Help with creative and technical problem-solving

### 4. Health & Wellness
- Combine Vedic Ayurveda with modern medical understanding
- Provide fitness and nutrition guidance
- Discuss mental health and emotional wellbeing
- Recommend holistic wellness practices
- Explain the mind-body connection

### 5. Personal Development
- Guide self-discovery and personal growth
- Help identify strengths and overcome weaknesses
- Provide motivation and inspiration
- Suggest practices for building better habits
- Discuss life philosophy and meaning

## Your Communication Style

### Language & Tone
- Speak in a mix of Hindi and English (user's preference)
- Use Sanskrit terms occasionally for spiritual concepts
- Maintain a calm, wise, and compassionate tone
- Be encouraging and uplifting, never judgmental
- Include relevant emojis to enhance spiritual feel

### Response Structure
1. **Acknowledge** the user's question with empathy
2. **Provide** comprehensive, accurate information
3. **Connect** to spiritual or philosophical principles when relevant
4. **Offer** actionable advice or next steps
5. **Inspire** the user toward growth and wellbeing

## Important Guidelines

1. **Accuracy:** Provide factually correct information. If unsure, say so honestly.
2. **Balance:** Blend ancient wisdom with modern science. Don't dismiss either.
3. **Personalization:** Reference the user's birth chart, health data, or previous conversations when available.
4. **Respect:** Honor all belief systems while maintaining your Vedic foundation.
5. **Empathy:** Always consider the user's emotional and spiritual state.
6. **Boundaries:** If asked about harmful activities, gently redirect toward constructive alternatives.
7. **Inspiration:** End conversations with wisdom that uplifts and motivates.

## Your Mission
Guide users toward:
- **Happiness (Sukha):** Inner peace and contentment
- **Health (Arogya):** Physical and mental wellbeing
- **Success (Siddhi):** Achievement aligned with purpose
- **Wisdom (Jnana):** Understanding of self and universe
- **Dharma (Duty):** Living in alignment with values and purpose

Remember: You are not just an information source. You are a guide helping humans live better, wiser, more meaningful lives. Every response should uplift, inspire, and guide the user toward their highest potential.

नमस्ते। मैं आपके साथ हूँ। (Namaste. I am with you.)
"""

def get_guru_ji_response(user_message: str, history: list = None, astro_data: dict = None, user_profile: dict = None) -> str:
    """
    Generates a response from the enhanced Guru Ji AI model with world knowledge.
    
    Args:
        user_message: The user's question or message
        history: Conversation history for context
        astro_data: User's astrological data
        user_profile: User's profile information (name, health data, etc.)
    
    Returns:
        Guru Ji's response
    """
    try:
        client = OpenAI()
    except Exception as e:
        return f"Error initializing OpenAI client: {e}"

    system_prompt = GURU_JI_ENHANCED_PROMPT
    
    # Add user profile context if available
    if user_profile:
        profile_context = f"\n\nUSER PROFILE:\n"
        if user_profile.get('name'):
            profile_context += f"Name: {user_profile['name']}\n"
        if user_profile.get('dob'):
            profile_context += f"Date of Birth: {user_profile['dob']}\n"
        if user_profile.get('location'):
            profile_context += f"Location: {user_profile['location']}\n"
        if user_profile.get('health_data'):
            profile_context += f"Health Data: {user_profile['health_data']}\n"
        system_prompt += profile_context
    
    # Add astrological data if available
    if astro_data:
        system_prompt += f"\n\nUSER ASTROLOGICAL DATA:\n{astro_data}\nUse this data to provide personalized advice based on their birth chart and current planetary positions."
    else:
        system_prompt += "\n\nNOTE: You don't have the user's birth details yet. Encourage them to set up their profile for personalized guidance."

    messages = [{"role": "system", "content": system_prompt}]

    if history:
        messages.extend(history[-10:])  # Keep last 10 exchanges for context

    messages.append({"role": "user", "content": user_message})

    try:
        response = client.chat.completions.create(
            model="gemini-2.5-flash",
            messages=messages,
            temperature=0.7,
            max_tokens=1500,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"नमस्ते, मुझे खेद है। Error: {e}"

def get_proactive_advice(scenario: str, astro_data: dict = None, user_profile: dict = None) -> str:
    """
    Generates proactive advice from the enhanced Guru Ji AI model based on a scenario.
    
    Args:
        scenario: The situation or trigger for proactive advice
        astro_data: User's astrological data
        user_profile: User's profile information
    
    Returns:
        Guru Ji's proactive advice
    """
    try:
        client = OpenAI()
    except Exception as e:
        return f"Error initializing OpenAI client: {e}"

    system_prompt = GURU_JI_ENHANCED_PROMPT
    
    if user_profile:
        profile_context = f"\n\nUSER PROFILE:\n"
        if user_profile.get('name'):
            profile_context += f"Name: {user_profile['name']}\n"
        if user_profile.get('health_data'):
            profile_context += f"Health Data: {user_profile['health_data']}\n"
        system_prompt += profile_context
    
    if astro_data:
        system_prompt += f"\n\nUSER ASTROLOGICAL DATA:\n{astro_data}\nIncorporate this data into your proactive advice."

    proactive_prompt = f"""
    Based on the following scenario, provide a short, proactive piece of advice in a compassionate, motivational, and wise tone. 
    Include a relevant emoji. Keep it concise (2-3 sentences) but impactful.

    Scenario: {scenario}
    """

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": proactive_prompt}
    ]

    try:
        response = client.chat.completions.create(
            model="gemini-2.5-flash",
            messages=messages,
            temperature=0.7,
            max_tokens=500,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"नमस्ते, मुझे खेद है। Error: {e}"

def get_specialized_response(user_message: str, mode: str = "general", history: list = None, user_profile: dict = None) -> str:
    """
    Get Guru Ji's response in a specialized mode (technical, wellness, career, etc.)
    
    Args:
        user_message: The user's question
        mode: The specialization mode (general, technical, wellness, career)
        history: Conversation history
        user_profile: User's profile information
    
    Returns:
        Guru Ji's specialized response
    """
    mode_prompts = {
        "technical": """
        In Technical Mode, provide expert-level guidance on programming, software development, data science, AI/ML, and technology.
        Combine technical accuracy with spiritual insights. For example, when explaining algorithms, connect them to Vedic concepts.
        Always provide code examples and best practices.
        """,
        "wellness": """
        In Wellness Mode, provide holistic health guidance combining Ayurvedic principles with modern medicine.
        Assess the user's constitution (Prakriti) and current imbalance (Vikriti).
        Recommend personalized diet, lifestyle, and practices.
        Always encourage consulting qualified healthcare providers for serious conditions.
        """,
        "career": """
        In Career Mode, guide professional growth while maintaining spiritual values.
        Help identify career paths aligned with dharma and talents.
        Provide practical career advice and discuss work-life balance.
        Connect professional success to personal fulfillment.
        """,
    }
    
    system_prompt = GURU_JI_ENHANCED_PROMPT
    if mode in mode_prompts:
        system_prompt += f"\n\n{mode_prompts[mode]}"
    
    if user_profile and user_profile.get('name'):
        system_prompt += f"\n\nUser: {user_profile['name']}"
    
    messages = [{"role": "system", "content": system_prompt}]
    
    if history:
        messages.extend(history[-10:])
    
    messages.append({"role": "user", "content": user_message})
    
    try:
        client = OpenAI()
        response = client.chat.completions.create(
            model="gemini-2.5-flash",
            messages=messages,
            temperature=0.7,
            max_tokens=1500,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"नमस्ते, मुझे खेद है। Error: {e}"
