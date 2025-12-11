# הוראות העלאת קבצים ל-GitHub

## דרישות מוקדמות
1. **התקן Git** (אם עדיין לא מותקן):
   - הורד מ: https://git-scm.com/download/win
   - התקן והפעל מחדש את PowerShell

## שלבים להעלאת הקבצים

### אפשרות 1: שימוש בסקריפט (מומלץ)
הרץ את הפקודה הבאה ב-PowerShell:
```powershell
.\push_to_github.ps1
```

### אפשרות 2: פקודות ידניות
הרץ את הפקודות הבאות בסדר:

```powershell
# אתחול מאגר Git
git init

# הוספת המאגר המרוחק
git remote add origin https://github.com/Ambai-dev/my-tested-project.git

# הוספת כל הקבצים
git add .

# יצירת commit
git commit -m "Initial commit: Add project files"

# שינוי שם הסניף ל-main
git branch -M main

# העלאה ל-GitHub (תתבקש להזין שם משתמש וסיסמה/Token)
git push -u origin main
```

## הערות חשובות
- אם המאגר כבר קיים, ייתכן שתצטרך למחוק את ה-remote הקיים תחילה:
  ```powershell
  git remote remove origin
  ```
- אם אתה משתמש ב-authentication עם Token, צור Personal Access Token מ-GitHub Settings > Developer settings > Personal access tokens
- אם יש שגיאת authentication, נסה להשתמש ב-GitHub CLI או ב-Token במקום סיסמה

## קבצים שיועלו:
- excel_violin_plot.py
- git_github_explained.html
- index.html
- israeli_stocks.html
- ml_interactive_visualization.html
- ml_prediction.py
- protein_folding.html
- requirements.txt

