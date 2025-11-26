# Chatbot with GitHub Models

צ'אטבוט בעברית המשתמש ב-GitHub Models API (GPT-4o-mini) עם ממשק Gradio.

## תיאור

פרויקט זה מספק ממשק צ'אט אינטראקטיבי המתחבר ל-GitHub Models API ומאפשר שיחה עם מודל GPT-4o-mini בעברית.

## דרישות מקדימות

- Python 3.8 ומעלה
- GitHub Token עם גישה ל-GitHub Models API
- חיבור לאינטרנט

## התקנה

1. שכפל את הפרויקט:
```bash
git clone https://github.com/YOUR_USERNAME/convertToCli.git
cd convertToCli
```

2. התקן את התלויות:
```bash
pip install openai gradio python-dotenv
```

או דרך pyproject.toml:
```bash
pip install -e .
```

## הגדרה

1. צור קובץ `.env` בתיקיית הפרויקט:
```
GITHUB_TOKEN=your_github_token_here
```

2. (אופציונלי) ערוך את קובץ `system_prompt.txt` כדי להתאים את התנהגות הבוט.

## הפעלה

הרץ את האפליקציה:
```bash
python main.py
```

הממשק יפתח בדפדפן בכתובת: `http://localhost:7860`

## מבנה הפרויקט

```
convertToCli/
├── main.py              # קוד ראשי של האפליקציה
├── system_prompt.txt    # הנחיות מערכת למודל AI
├── pyproject.toml       # הגדרות הפרויקט ותלויות
├── README.md            # תיעוד הפרויקט
├── .env                 # משתני סביבה (לא נכלל ב-git)
└── .gitignore          # קבצים להתעלמות ב-git
```

## שימוש

1. פתח את הדפדפן בכתובת המוצגת בטרמינל
2. כתוב הודעה בשדה הטקסט
3. לחץ Enter או על כפתור השליחה
4. קבל תשובה מהבוט

דוגמאות לשאלות:
- "שלום, מי אתה?"
- "ספר לי בדיחה"
- "מה ההבדל בין Python ל-JavaScript?"
- "תן לי רעיון לפרויקט תכנות"

## טכנולוגיות

- **Python** - שפת התכנות
- **OpenAI SDK** - להתחברות ל-GitHub Models API
- **Gradio** - ממשק משתמש אינטראקטיבי
- **python-dotenv** - לניהול משתני סביבה

## אבטחה

⚠️ **חשוב:** אל תעלה את קובץ `.env` ל-GitHub! הקובץ מכיל את ה-GitHub Token שלך.

## רישיון

פרויקט זה זמין לשימוש חופשי.

## תרומות

תרומות מתקבלות בברכה! אנא פתח Issue או Pull Request.

## יוצר

נוצר עם ❤️ באמצעות GitHub Models API