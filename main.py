import os
from openai import OpenAI
import gradio as gr
from dotenv import load_dotenv

# טעינת משתני סביבה מקובץ .env
load_dotenv()

# אתחול לקוח GitHub Models (דרך OpenAI SDK)
client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.getenv("GITHUB_TOKEN")
)

def load_system_prompt():
    """טעינת סיסטם פרומפט מקובץ"""
    try:
        with open("system_prompt.txt", "r", encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        return "אתה עוזר AI מועיל ומנומס שעונה בעברית."

def chat_with_github(message, history):
    """
    פונקציה שמתקשרת עם GitHub Models API ומחזירה תשובה
    
    Args:
        message: ההודעה הנוכחית מהמשתמש
        history: היסטוריית השיחה
    
    Returns:
        תשובת הבוט
    """
    # המרת ההיסטוריה לפורמט של OpenAI
    messages = [
        {"role": "system", "content": load_system_prompt()}
    ]
    
    # הוספת ההיסטוריה - Gradio 6.0 מחזיר dict עם role ו-content
    for msg in history:
        if isinstance(msg, dict):
            messages.append(msg)
        elif isinstance(msg, (list, tuple)) and len(msg) == 2:
            user_msg, bot_msg = msg
            messages.append({"role": "user", "content": user_msg})
            if bot_msg:
                messages.append({"role": "assistant", "content": bot_msg})
    
    # הוספת ההודעה הנוכחית
    messages.append({"role": "user", "content": message})
    
    try:
        # שליחת בקשה ל-GitHub Models API
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.7,
            max_tokens=1000
        )
        
        # החזרת התשובה
        return response.choices[0].message.content
    
    except Exception as e:
        return f"❌ שגיאה: {str(e)}\n\nודא שיש לך GitHub Token תקין בקובץ .env"

def main():
    """יצירת ממשק Gradio לצ'אט"""
    
    # יצירת ממשק צ'אט - Gradio 6.0.0
    demo = gr.ChatInterface(
        fn=chat_with_github,
        examples=[
            "שלום, מי אתה?",
            "ספר לי בדיחה",
            "מה ההבדל בין Python ל-JavaScript?",
            "תן לי רעיון לפרויקט תכנות"
        ]
    )
    
    # הפעלת השרת
    demo.launch(
        share=False  # שנה ל-True כדי לקבל לינק ציבורי
    )

if __name__ == "__main__":
    main()
