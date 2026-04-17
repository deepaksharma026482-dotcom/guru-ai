import os
from openai import OpenAI
from pathlib import Path

def generate_guru_ji_voice(text: str, output_filename: str = "guru_ji_response.mp3") -> str:
    """
    Generates a voice response from Guru Ji using OpenAI's TTS API.
    
    Args:
        text: The text to convert to speech.
        output_filename: The name of the output audio file.
        
    Returns:
        The path to the generated audio file.
    """
    try:
        client = OpenAI()
        
        # Define the path for the static folder
        static_audio_dir = Path(__file__).parent / "static" / "audio"
        static_audio_dir.mkdir(parents=True, exist_ok=True)
        
        speech_file_path = static_audio_dir / output_filename
        
        # Using a calm, wise voice (e.g., 'alloy' or 'onyx')
        response = client.audio.speech.create(
            model="tts-1",
            voice="onyx", # 'onyx' is deep and wise, suitable for Guru Ji
            input=text
        )
        
        response.stream_to_file(speech_file_path)
        
        # Return the relative path for the web server
        return f"/audio/{output_filename}"
        
    except Exception as e:
        print(f"Error generating voice: {e}")
        return None

if __name__ == "__main__":
    # Test the voice engine
    test_text = "Namaste mere bachche. Aaj ka din aapke liye bahut shubh hai."
    audio_path = generate_guru_ji_voice(test_text)
    print(f"Generated audio at: {audio_path}")
