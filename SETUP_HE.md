# הוראות התקנה והרצה - TripPlanning

## 1. התקנת תלויות

מומלץ (לא חובה) ליצור סביבה וירטואלית:

```
python -m venv venv
venv\Scripts\activate      (Windows)
```

התקנת הספריות הנדרשות:

```
pip install -r requirements.txt
```

---

## 2. הגדרת משתני סביבה (.env)

העתק את `.env.example` לקובץ בשם `.env`, ומלא בו מפתחות API אמיתיים:

| משתנה | חובה? | מקור |
|---|---|---|
| `OPENAI_API_KEY` | חובה | https://platform.openai.com |
| `SERPER_API_KEY` | חובה | https://serper.dev (2,500 חיפושים חינם) |
| `OPENWEATHER_API_KEY` | חובה | https://openweathermap.org/api (טיר חינמי) |

> **לתשומת לב:** מפתח OpenWeatherMap חדש יכול לקחת עד כשעתיים עד שיופעל.

**Frankfurter** (המרת מטבע) ו-**OpenStreetMap** (גיאולוקציה/ניווט) אינם דורשים מפתח API כלל.

---

## 3. הגדרת Google Calendar (credentials.json)

כדי שסוכן Itinerary Planner יוכל לסנכרן אירועים ליומן Google:

1. היכנס ל-[console.cloud.google.com](https://console.cloud.google.com) וצור פרויקט חדש
2. הפעל את **Google Calendar API** (APIs & Services → Library)
3. הגדר **OAuth consent screen**: User type = External, הוסף את עצמך כ-Test user
4. צור **OAuth Client ID** מסוג **"Desktop app"** (APIs & Services → Credentials)
5. הורד את קובץ ה-JSON, שנה את שמו ל-`credentials.json`, ושים בתיקיית השורש של הפרויקט

בהרצה הראשונה שמפעילה את כלי היומן, ייפתח דפדפן לאישור הרשאה - זה חד-פעמי. לאחר האישור ייווצר אוטומטית קובץ `token.json` שיישמר לשימוש חוזר.

> אם אין ברצונך להגדיר את זה - הפרויקט ימשיך לעבוד תקין לגמרי, בלי היכולת הזו בלבד.

---

## 4. הרצת הפרויקט

כל הפקודות מורצות מתיקיית השורש של הפרויקט (התיקייה שבה נמצא `requirements.txt`).

**הרצת סוכן בודד** (לדוגמה - Destination Researcher):

```
python agents/destination_researcher.py
```

סוכנים זמינים: `destination_researcher.py`, `local_expert.py`, `itinerary_planner.py`, `budget_advisor.py`, `booking_assistant.py`

**הרצת כל המערכת הרב-סוכנית יחד** (5 הסוכנים מתואמים כ-Team אחד):

```
python agents/trip_planning_team.py
```

כל קובץ מכיל שאלת דוגמה מובנית (בסוף הקובץ, בחלק `if __name__ == "__main__"`). אפשר לערוך את השאלה שם, או לייבא את הסוכן/ה-Team מקובץ Python אחר ולהפעיל בקשה משלך דרך `agent.print_response("...")` / `team.print_response("...")`.

---

## 5. מבנה הפרויקט

| קובץ/תיקייה | תיאור |
|---|---|
| `README_HE.md` | תיאור הפרויקט (נאמן למקור ה-PDF) |
| `TASKS.md` | מעקב משימות והחלטות טכניות (קובץ עבודה פנימי, לא נכלל ב-git) |
| `requirements.txt` | תלויות Python |
| `.env.example` | תבנית למשתני סביבה |
| `agents/` | קוד 5 הסוכנים + קובץ תיאום ה-Team |
| `PDF/` | קובץ דרישות הפרויקט המקורי |
