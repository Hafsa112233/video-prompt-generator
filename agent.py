import os
from groq import Groq
from dotenv import load_dotenv
from tools import read_pdf

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_video_prompt(pdf_path: str) -> str:
    
    print("📄 Reading PDF...")
    pdf_result = read_pdf(pdf_path)
    
    if pdf_result["status"] == "error":
        print(f"Error: {pdf_result['error']}")
        return None
    
    scenes_text = pdf_result["text"]
    print(f"✅ Successfully read {pdf_result['pages']} page(s)!")
    
    print("\n🤖 Generating Runway Multi-Shot prompt...")
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """You are a professional video director specializing in 
                Runway AI Multi-Shot video generation.
                
                When given scene descriptions, generate ONE simple, clear overall prompt
                that describes the entire video story.
                
                Rules:
                - Write ONE paragraph, maximum 50 words
                - Describe the overall story, mood and visual style
                - Mention the main subject and setting
                - Include lighting and atmosphere
                - Keep it simple — Runway will figure out the shots!
                - End with: cinematic, photorealistic, smooth motion
                
                Do NOT number scenes or use bullet points.
                Just write one flowing paragraph!"""
            },
            {
                "role": "user",
                "content": f"""Here are the scene descriptions:

{scenes_text}

Generate ONE simple Runway Multi-Shot prompt that captures the whole story!"""
            }
        ],
        temperature=0.7,
        max_tokens=500
    )
    
    video_prompt = response.choices[0].message.content
    return video_prompt


if __name__ == "__main__":
    pdf_path = input("Enter the path to your PDF file: ")
    
    result = generate_video_prompt(pdf_path)
    
    if result:
        print("\n" + "="*60)
        print("🎬 RUNWAY MULTI-SHOT PROMPT:")
        print("="*60)
        print(result)
        print("="*60)
        
        with open("video_prompt_output.txt", "w") as f:
            f.write(result)
        print("\n✅ Prompt saved to 'video_prompt_output.txt'!")
        print("💡 Paste this into Runway's Multi-Shot app!")