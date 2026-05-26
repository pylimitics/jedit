# Jedit User Guide

**A Simple Journal App for macOS**

## What is Jedit?

Jedit is a minimalist journal application designed for daily writing. It automatically creates a new text file for each day and saves your entries in a location you choose. Think of it as a digital equivalent of a daily diary, but with the convenience of automatic file naming and organization.

## Getting Started

### First Launch
When you first open Jedit, it will:
- Create a new journal entry for today
- Add today's date at the top (like "July 18 2025")
- Position your cursor ready for typing
- Automatically save the file in your Documents/Journal folder

### Your First Entry
Simply start typing below the date. Your text is automatically saved as you work, so you don't need to worry about losing your writing.

## Daily Use

### Starting a New Day
Each time you open Jedit, it automatically:
- **If you haven't written today yet:** Creates a new file with today's date
- **If you already have an entry for today:** Opens your existing entry so you can continue writing

This means you can close and reopen Jedit throughout the day without losing your work or creating duplicate files.

### File Names
By default, your journal files are named using the pattern `mmm_dd_yy.txt`, such as:
- `jul_18_25.txt` for July 18, 2025
- `dec_25_25.txt` for December 25, 2025

## Menu Options

### File Menu
- **New Entry (⌘N):** Creates a new journal entry for today (or opens existing one)
- **Open... (⌘O):** Browse and open any text file
- **Save (⌘S):** Manually save your current entry
- **Save As... (⌘⇧S):** Save your entry with a different name or location
- **Settings...:** Customize where files are saved and how they're named
- **Quit (⌘Q):** Close the application

### Edit Menu
Standard text editing options you're familiar with:
- **Undo/Redo:** Fix mistakes
- **Cut/Copy/Paste:** Move text around
- **Select All:** Select all text in your entry

## Customizing Jedit

### Changing Where Files Are Saved
1. Go to **File → Settings...**
2. Click **Browse...** next to "Default Directory"
3. Choose where you want your journal files saved
4. Click **Save**

Common choices might be:
- Desktop/Journal
- Documents/My Journal
- iCloud Drive/Journal (for syncing across devices)

### Changing File Names
If you prefer different file naming:
1. Go to **File → Settings...**
2. Modify the "Filename Pattern" field
3. Click **Save**

**Examples:**
- `%Y-%m-%d.txt` creates files like `2025-07-18.txt`
- `Journal_%B_%d.txt` creates files like `Journal_July_18.txt`
- `%A.txt` creates files like `Friday.txt` (overwrites each week)

## Working with Your Journal Files

### Finding Your Files
Your journal entries are saved as regular text files that you can:
- Open in any text editor (TextEdit, Pages, etc.)
- Search using Spotlight
- Back up to cloud storage
- Email or share like any document

### Opening Previous Entries
- Use **File → Open...** to browse and open any previous journal entry
- Your journal files are organized in the folder you specified in Settings

### Multiple Entries
You can have multiple journal windows open at once by:
- Opening different dates using **File → Open...**
- Each entry opens in its own window

## Tips for Daily Journaling

### Making It a Habit
- Keep Jedit in your Dock for easy access
- Consider opening it as part of your morning or evening routine
- The automatic date stamps help you track your writing consistency

### Organizing Your Thoughts
Since each day gets its own file, you might want to:
- Start with the most important events of the day
- Use simple formatting like dashes or numbers for lists
- Don't worry about perfect writing—this is your personal space

### Backup Your Journals
Since these are important personal files:
- Make sure your journal folder is included in Time Machine backups
- Consider saving to iCloud Drive or Dropbox for extra security
- The files are plain text, so they're small and easy to backup

## Troubleshooting

### "I can't find my journal files"
Check the default directory in **File → Settings...** to see where files are being saved.

### "The app won't start"
Make sure you have Python 3 installed on your Mac. Contact your tech-savvy friend who set up the app for assistance.

### "I accidentally deleted today's entry"
Check your Trash folder. Journal files can be restored like any other document.

### "I want to change yesterday's entry"
Use **File → Open...** and browse to yesterday's file, or navigate to your journal folder in Finder and double-click the file you want to edit.

## Privacy Note

Your journal entries are stored only on your Mac (or in the cloud storage you choose). Jedit doesn't send your writing anywhere or connect to the internet. Your thoughts remain completely private.
