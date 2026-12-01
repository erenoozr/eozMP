# eozMP — User Manual

eozMP is a music player for Windows that organizes your songs by artist and album, shows covers and synced lyrics,
and can find and download music through Soulseek. This manual takes you from an empty PC to a working player,
step by step.

**Contents:** [What you need](#what-you-need) · [Installing](#installing-eozmp) · [First start](#first-start-adding-your-music) ·
[Finding your way around](#finding-your-way-around) · [Playing music](#playing-music) ·
[Lyrics, mini player and fullscreen](#lyrics-mini-player-and-fullscreen) ·
[Playlists, Browse, Search, Home and Stats](#playlists-browse-search-home-and-stats) ·
[New in 1.7.2](#new-in-172) · [New in 1.7.1](#new-in-171) · [New in 1.7](#new-in-17) · [New in 1.6.2](#new-in-162) · [New in 1.6.1](#new-in-161) · [New in 1.6](#new-in-16) · [New in 1.5.1](#new-in-151) · [New in 1.5](#new-in-15) · [New in 1.4](#new-in-14) · [New in 1.3](#new-in-13) ·
[Soulseek](#soulseek-logging-in-and-downloading) · [Preferences](#making-it-yours-preferences) ·
[Optional extras](#optional-extras-mpv-vlc-equalizer-and-visualizer) · [Backups and updates](#backups-updates-and-your-data) ·
[Troubleshooting](#troubleshooting) · [Shortcuts](#keyboard-and-mouse-shortcuts)

## What you need

| Item | Needed? | Where it comes from |
| --- | --- | --- |
| A Windows 10 or 11 PC | Yes | |
| `eozMP-Setup-1.7.2.exe` | Yes | The [latest release](../../releases/latest) of this repository |
| Your music files (mp3, flac, m4a, wav, ogg and more) | Yes | Your own folders |
| An internet connection | For lyrics and covers | |
| Python 3 | Only to build eozMP yourself | [python.org/downloads](https://www.python.org/downloads/) |
| slskd (a small Soulseek program) | Only for Soulseek | Included in the installer |
| mpv (libmpv-2.dll) | For gapless playback, ReplayGain, the equalizer | [mpv.io/installation](https://mpv.io/installation/) |
| VLC | Only if you don't use mpv and want the equalizer | The installer can download it, or [videolan.org](https://www.videolan.org/) |

A Soulseek account is free. slskd creates it for you the first time it connects (see the Soulseek section).

## Installing eozMP

### The easy way: the installer

1. Open the [latest release](../../releases/latest) and download **eozMP-Setup-1.7.2.exe** under *Assets*.
2. Double-click it. If Windows shows a blue **Windows protected your PC** box, click **More info**, then
   **Run anyway**. This happens because the app is new and unsigned.
3. Pick a language (English or Türkçe). Setup then asks, step by step, what to install:
   - **eozMP** (always)
   - **Soulseek support (slskd)**: ticked by default
   - **VLC**: only needed for the equalizer; it is downloaded during setup (about 45 MB)
   - a **desktop shortcut**
4. If you chose Soulseek, type a Soulseek user name and password and pick a downloads folder. Setup writes all of
   slskd's settings and connects eozMP to it, so the manual Soulseek steps further down are already done for you.
   (If slskd was already set up on this PC, setup leaves its settings alone.)
5. Click **Finish**. eozMP starts slskd by itself, quietly in the background, whenever it runs.

No Python is needed. **Soulseek Guide.txt** (and the Turkish **Soulseek Rehberi.txt**) in the Start menu explain
Soulseek in detail. Uninstall eozMP from **Settings → Apps**; your music, settings and Soulseek account are kept.

### Building it yourself

1. Install Python from [python.org/downloads](https://www.python.org/downloads/). On the first installer screen,
   tick **Add Python to PATH**, then click **Install Now**.
2. On this repository's page, click the green **Code** button → **Download ZIP**, and extract it.
3. Double-click **build_exe.bat**. A black window installs everything eozMP uses (PyQt6, mutagen, numpy,
   PyInstaller, python-mpv and python-vlc), then builds the app. The first time takes a few minutes.
4. When it says **Done!**, `eozMP.exe` is on your Desktop (and in the `dist` folder).
5. To build the installer as well, install [Inno Setup 6](https://jrsoftware.org/isdl.php) and double-click
   **build_setup.bat**: it downloads slskd and fpcalc once and writes `installer\Output\eozMP-Setup-x.y.exe`.

To run it straight from the source instead: open the extracted folder, click the address bar, type `cmd`,
press Enter, then run:

```
pip install -r requirements.txt
python musicplayer.py
```

The build command `build_exe.bat` runs, if you ever want to type it yourself:

```
python -m PyInstaller --noconfirm --onefile --windowed --name eozMP --icon eozMP.ico --hidden-import mpv --hidden-import vlc musicplayer.py
```

**Publishing a new version:** raise `APP_VERSION` near the top of `musicplayer.py` (for example to `"1.2"`),
build the exe, and publish a GitHub release whose tag is `v` plus that number (`v1.2`). eozMP compares its own
`APP_VERSION` with the newest release tag to tell people a new version is out.

## First start: adding your music

Tell eozMP where your music is, and it builds your library by itself.

1. In the top menu, click **Library → Add music folder...** and pick the folder that holds your music.
   Subfolders are included.
2. Wait while it scans. The first scan reads every file, so a big library can take a minute or two;
   after that, starting is quick.
3. Your library appears on the left as **Artist → Album**. Songs with "feat." and collaborations
   ("A, B", "A & B", "A x B") are filed under the first artist.
4. Missing album covers are looked up online automatically (iTunes, then MusicBrainz).

To add more folders or remove one later, open **Preferences → Library**.

## Finding your way around

The window has four parts: the top menu, the left panel, the main area on the right, and the bottom bar.

| Part | What's there |
| --- | --- |
| Top menu | **Library** (folders, rescan, covers, organize downloads, backup), **Playlists**, **Soulseek**, **Stats**, **Preferences**, **Help** |
| Left panel, top | The eozMP name with **back / forward arrows**, the **Search** box, a **Soulseek search** icon and a **Downloads** icon (it shows a number while files download) |
| Left panel, tabs | **Home**, **Library** (artists and albums), **Playlists**, **Browse** (genres and decades), plus a **Sort** link (A-Z, Recently added, Most played) |
| Main area | The page you opened: home, an album, an artist, a playlist, lyrics, search results, stats, Soulseek or downloads |
| Bottom bar | The cover and song name (click the title or album to open the album, the artist to open their page), the current lyric line, the heart, and the progress bar |
| Bottom controls | Previous, play/pause, next, shuffle, repeat, Lyrics, Queue, EQ, mini player, fullscreen, mute and volume |

Two small tricks: click the song length under the progress bar to switch to **time left**, and click any album
cover to see it full size.

## Playing music

Double-click any song to play it; eozMP then carries on through the rest of the album and your library.

- **Albums and artists:** an album page has **Play album** and **Shuffle album**; an artist page has **Play all**
  and **Shuffle**. Click an artist's name anywhere to open their page.
- **Right-click** a song, album or artist for: Play, Play next, Add to queue, Add to / Remove from Favorites,
  Add to playlist, Song info and Show in folder.
- **Drag and drop:** drag songs, albums or artists onto a playlist (in the Playlists tab) or onto the **Queue** button.
- **Shuffle** picks songs at random without repeats until everything has played once. **Previous** always goes
  back to the song you actually heard.
- **Repeat** cycles through off, repeat all (the list starts over) and repeat one (the same song again).
- **Favorites:** click the heart next to the song (or press Ctrl+D). Your favorites show on the Home page.

### The queue panel

Click **Queue** (or press Ctrl+U) and a see-through panel slides in from the right.

- It shows **Now playing** and the songs you queued, which always play before the rest.
- Drag songs to reorder them. Click the **x** on a song to remove it, or select songs and press Delete.
- **Shuffle** mixes up the queue; **Clear** empties it.
- Click next to the panel, press Esc or click Queue again to close it.

### Keeps playing in the background

Closing the window keeps eozMP playing in the **system tray** (the small icons near the clock). Right-click the
tray icon for controls or **Quit eozMP**. Your keyboard's play/pause, next and previous keys work even when eozMP
isn't the active window.

## Lyrics, mini player and fullscreen

### Lyrics

Click **Lyrics** (or press Ctrl+L). Synced lyrics follow the song, with the current line kept in the middle.

- eozMP looks for lyrics in this order: a `.lrc` or `.txt` file next to the song, lyrics inside the song file,
  then the free lrclib.net database.
- **Search online** (next to the source text) looks the song up again. **Add manually** opens the song's folder
  and copies the right file name: save your lyrics there as a `.txt` (or a synced `.lrc`) file and they appear as
  soon as you save.
- Click a line to jump to that moment. Scroll yourself and the lyrics stop following for a few seconds, then
  glide back.

### Mini player

Click the mini player button (or press Ctrl+Shift+M) for a small window that stays on top of everything.

- Drag it anywhere; near a screen edge it snaps into place.
- Click or drag along its bottom bar to jump in the song; scroll the mouse wheel over it to change the volume.
- Double-click it (or use its expand button) to go back to the full player. Right-click for **Close eozMP**.

### Fullscreen player

Click the fullscreen button (or press F11). The cover and controls are on the left, the lyrics on the right, over
a slowly moving blurred background.

- The controls and mouse pointer fade after about 3 seconds without movement; move the mouse to bring them back.
- Top right: **–** leaves fullscreen, **✕** closes eozMP completely. Esc also leaves fullscreen.
- Space pauses; the Left and Right arrow keys skip. In the last 15 seconds of a song, an **Up next** card shows
  what comes next.

## Playlists, Browse, Search, Home and Stats

- **Playlists:** open the Playlists tab and click **+ New playlist** (or press Ctrl+N). Add songs by
  right-clicking them (**Add to playlist**) or by dragging them onto the playlist's name. On a playlist's page you
  can Play, Shuffle, Rename and Delete; right-click a song to move it up or down or remove it.
- **Browse:** the Browse tab lists your genres and decades. Click one to see its albums, with **Play all** and
  **Shuffle**. Genres come from your songs' tags.
- **Search:** type in the Search box (Ctrl+F). Results show as Artists, Albums and Songs. Press **Enter** to also
  search Soulseek (see the next section).
- **Home:** Recently played, Recently added and your Favorites as rows of covers. Open it with the Home tab or Ctrl+H.
- **Stats:** click **Stats** in the top menu for listening time, plays, top songs, artists and albums for the last
  7 days, 30 days, this year or all time. A song counts as played after 30 seconds, or half of it if it's short.
- **Back and forward:** the arrows at the top left (or Alt+Left / Alt+Right, or your mouse's side buttons) take you
  through the pages you visited.

## Soulseek: logging in and downloading

eozMP talks to Soulseek through **slskd**, a small free program that runs in the background and holds your
Soulseek login. You set it up once; after that, just keep slskd running whenever you want to use Soulseek.

### 1. Get slskd

1. Go to [github.com/slskd/slskd/releases](https://github.com/slskd/slskd/releases) and scroll to **Assets** under
   the newest release.
2. Download the file whose name ends in **win-x64.zip**. Do not pick "Source code": it has no program in it.
3. Right-click the zip, choose **Extract All**, and open the extracted folder.
4. Double-click **slskd.exe**. A black window opens; leave it open, that is slskd running.
5. In your browser, go to `localhost:5030` and log in with username `slskd` and password `slskd`.

### 2. Log in to Soulseek (the settings file)

1. Press **Windows key + R**, type `%localappdata%\slskd` and press Enter.
2. Right-click **slskd.yml**, choose **Open with → Notepad**.
3. Go to the very bottom of the file and paste this, then change the parts described below:

```yaml
soulseek:
  username: "mymusic_7391"
  password: "PickAPassword123"

directories:
  downloads: C:\Users\YOURNAME\Music\Soulseek

web:
  ip_address: 127.0.0.1
  authentication:
    username: slskd
    password: PickAnotherPassword456
    api_keys:
      eozmp:
        key: PUT-ANY-LONG-RANDOM-TEXT-HERE-1234
        role: readwrite
        cidr: 127.0.0.1/32,::1/128
```

- **username / password (under soulseek):** make up a Soulseek name with some random numbers so nobody else has
  it, and a password with only letters and numbers. The account is created automatically the first time slskd
  connects; there is no separate sign-up.
- **downloads:** the folder where downloaded music should go. Replace `YOURNAME` with your Windows user name.
- **key:** type 20 or more random letters and numbers, like a password. eozMP needs this same text later, so copy
  it somewhere.
- **password (under web):** the password for the slskd page in your browser. Change it from the default `slskd`;
  from now on you log in to `localhost:5030` with `slskd` and this password.
- **ip_address and cidr:** these keep slskd to this PC only. Without them, anyone on the same Wi-Fi (a dorm,
  a café) could open your slskd page and use the key. Leave them as they are unless you know you need otherwise.
- Use spaces, never the Tab key, and keep the spacing exactly as shown. The words `soulseek:`, `directories:` and
  `web:` must each appear only once without a `#` in front.

4. Save (Ctrl+S), close the slskd window, and start `slskd.exe` again.
5. Refresh `localhost:5030`: it should say you're connected to Soulseek. If it says the server rejected your login,
   that username is taken; pick another one in the file and restart slskd.

### 3. Connect eozMP

1. In eozMP, open **Preferences → Soulseek**.
2. Fill in: slskd address `http://localhost:5030`, the **API key** (the long text from the file) and the
   **downloads folder** (the same folder as in the file).
3. Click **Test connection**. "Connected to slskd, and slskd is logged in to Soulseek." means it works. Click
   **OK**. If it says slskd isn't logged in, check the username and password under `soulseek:` in `slskd.yml`.

### 4. Finding and downloading music

- **From the search box:** type an artist or album and press **Enter**; this searches your own library. To look
  on Soulseek too, press **Search Soulseek too** under the results. A **From Soulseek** section shows how many
  people have answered and fills in when the search is done (usually within a minute or two), grouped by album
  with quality and size. Double-click a row, or select rows and click **Download selected**.
- **The Soulseek page:** click the Soulseek search icon next to the search box for a full results page with
  filters: Albums or Files, quality (lossless only, MP3 320k+), and free slots only.
- **Whole discography:** on the Soulseek page, click **Whole discography...** and type an artist. eozMP picks the
  best copy of every album; albums you already have come unticked.
- **Downloads:** the Downloads icon (with its number badge) shows progress. You can retry failed downloads, clear
  finished ones, or cancel.
- **Tidy library:** finished downloads are moved into your first music folder as `Artist / Album / 01 - Title` and
  show up in your library by themselves. You can turn this off or pick another folder in Preferences → Soulseek;
  **Library → Organize downloads now** tidies files you already have.
  Files that came with an album (`.cue`, `.log`, scans) move along with it. Organizing never deletes
  anything except folders it left empty.

- **Sharing:** Soulseek works because people share, so eozMP offers to share your music library (your music
  folders and the slskd downloads folder) with other Soulseek users. Only music files are shared, never pictures,
  documents or other files, and never a whole drive or your home folder. It asks you once before it starts. Sharing means
  uploading; in some countries that carries more legal risk than downloading, so only share music you have the
  right to share. **Preferences → Sharing** turns it off, adds more folders and shows how many files slskd shares.
  eozMP keeps this in its own marked part of `slskd.yml`; if you set up `shares:` there yourself, eozMP leaves
  sharing to you.

Soulseek is a file-sharing network. Only download music you're allowed to have.

## New in 1.7.2

Fixes; nothing new to learn.

- **The app font reaches everything:** the font you pick under Preferences → Appearance is now used by every part
  of eozMP. Some buttons, the song title in the play bar, the queue panel, the listening heatmap and desktop lyrics
  stayed in Times New Roman before.
- **Only one eozMP runs:** starting eozMP while it is already open (even hidden in the tray) brings that window
  forward. Two copies at once could save over each other's settings, playlists and stats. If the old one is still
  closing, eozMP says so; try again a moment later.
- **Esc on the Lyrics page** takes you back where you were (the queue panel, when open, closes first).
- **Closing eozMP** with the built-in audio engine can no longer freeze the window.
- **Setup** now keeps slskd's web page to this PC (`ip_address: 127.0.0.1` under `web:`), like section 7 of the
  Soulseek Guide.

## New in 1.7.1

Safer sharing, better translations and a safer phone remote.

- **Sharing is a real choice:** the one-time question now reads *Share my music* / *Don't share* (Esc or closing
  it means don't share). Only music files are shared: pictures, `.lrc` files, documents, videos and everything
  else in your folders stay private. A whole drive or your home folder is never shared, and Preferences →
  Sharing says so when one of your music folders is one. If you already share, the new rule is applied by itself.
- **DeepL for lyric translations:** **Connect → DeepL key (for lyric translation)...** takes your own free DeepL
  API key. Without one, MyMemory translates first and Google steps in when it can't; the reading in Latin letters
  and word lookup still come from Google.
- **Phone remote:** the secret code is twice as long and **New code** in the phone remote window makes a fresh one
  (phones with the old code can't use the remote any more). After updating, scan the code once again.
- **Setup** puts eozMP's license and the third-party notices in the eozMP folder and fpcalc's license next to it.
  Section 7 of the Soulseek Guide keeps slskd's key to this PC (`cidr: 127.0.0.1/32,::1/128`).

## New in 1.7

Sharing on Soulseek.

- **eozMP shares your music library** with other Soulseek users: your music folders, the slskd downloads folder
  and any extra folders you add. Soulseek works because people share, and some users only send files to people
  who share something. Before it shares anything, eozMP tells you once what is shared and that sharing means
  uploading, which in some countries carries more legal risk than downloading. Pressing Esc or closing that
  message leaves sharing off.
- **Preferences > Sharing** turns sharing on or off, lists what is shared, lets you add or remove extra folders
  and shows how many files slskd shares (or how far its scan is).
- eozMP writes only its own marked part of slskd.yml and asks slskd to scan the folders again when they change.
  If slskd.yml already has a `shares:` part of your own, eozMP leaves sharing to you.

## New in 1.6.2

A fix for slowdowns.

- **Games and other full-screen apps** no longer stutter because of eozMP. The full-screen player's moving
  background redrew the whole screen, and every lyric line over it, ten times a second, even on a second monitor
  behind a game. Now it stands still while another app runs full screen in front and moves on when you leave it.
  The music, the lyrics and the rest of the full-screen player work as before.

## New in 1.6.1

Fixes only.

- **VLC:** one damaged song at the start no longer moves eozMP to the built-in engine (and off the equalizer)
  for the rest of the session; that song is skipped instead. VLC also frees what it used for each song, and all
  of itself when you switch engines.
- **Switching engines** right as mpv moved on to the next song without a gap could skip a song; it can't any more.
- **Quitting:** jobs that end while eozMP closes no longer start new ones, cover jobs still running are waited
  for, and the media keys and Windows media controls are let go cleanly.
- An error in a background job is written to the error log without touching the window, which could crash it.
- **Translations:** words that were machine-translated in the wrong sense are fixed in all languages: *Play*
  ("play a game"), *Plays* ("theatre plays"), *Song*, *Rock* ("stone"), *Light* and *Dark* themes, the length
  column and more.

## New in 1.6

Fixes and safety; nothing new to learn.

- **Quitting** no longer crashes now and then.
- **Fix tags** really writes WAV, WMA and APE files (before, WAV and WMA were reported as fixed while nothing was
  written). Each file is written to a copy first, so a failed write leaves the song as it was. The song that's
  playing is skipped, and files that couldn't be changed are listed with the reason.
- **Covers:** one broken picture in a file no longer hides the others, a `cover.jpg` you add to a folder later
  shows after a rescan, and the next song's cover is read ahead so it appears at once.
- **Turkish tags** written by old taggers as Latin-1 (þ, ð, ý instead of ş, ğ, ı) are read right on a Turkish
  Windows. The library rereads its tags once after the update.
- **Preferences:** a broken setting no longer stops eozMP from opening, and a setting it doesn't know is no longer
  quietly changed when you click OK.
- **Setup** checks the Soulseek account in a silent install, makes the slskd keys with Windows' secure random
  source, and says so when a step fails. Downloaded slskd and fpcalc files are checked before use.

## New in 1.5.1

Fixes only.

- **Names in any alphabet:** *Find missing songs*, new releases, the wishlist and *Fix tags* now tell names in
  Cyrillic, Japanese, Arabic and other scripts apart.
- **Search** ignores case and accents (`istanbul` finds İstanbul, `beyonce` finds Beyoncé), in the search box and
  in the library list.
- **Find a better copy on Soulseek:** when the better copy arrives, only the same song of the same album (any
  edition, such as *Remastered*) is offered to be moved aside, and playlists, favorites and stats follow the new copy.
- **Repair moved songs** no longer picks a new place by the file name alone; the album or artist folder has to
  agree too. Other matches are still listed for you to choose.
- **Back up and restore:** keys and passwords are left out of the backup; a restore checks every file first and
  keeps the files you had as `….before-restore-<time>` copies.
- **Lyric translation:** a translation with missing lines is no longer kept; it is asked for again next time.
- **Saving:** if settings, playlists or stats can't be saved, the status bar says so.
- **Preferences → Soulseek:** the slskd API key is hidden; tick **Show** to see it.
- **Quitting** while eozMP is still moving files or writing tags lets that job finish first.

## New in 1.5

### Lyrics you can read, search and share

- **Reading in Latin letters:** on the Lyrics page click **Translate** and tick **Show how it's read (Latin
  letters)**. Lines in Japanese, Korean, Russian, Arabic, Hindi and other scripts get their reading in small italic
  letters under them (*yoru ni kakeru*), on their own or together with a translation. Without internet, Cyrillic,
  Greek, Korean and kana are still read on your PC.
- **Look up words:** right-click a lyric line → **Look up words...**. Click any word to see its meaning (noun, verb...)
  and how it's read, in the language you pick. Japanese and Chinese lines are split into words for you.
- **Share as a picture:** right-click a line → **Share as a picture...** (or click **Share** on the Lyrics page).
  Tick up to 8 lines and pick a look (**Blurred cover**, **Album colours**, **Midnight**, **Paper**) and a size
  (**Square**, **Story** for phones, **Wide**). The picture uses the album cover and its colours, and can carry the
  reading and the translation too. **Copy picture** or **Save as PNG...**.
- **Search in lyrics:** **Library → Search in lyrics...** (Ctrl+Shift+F). Type a few words you remember and every
  song whose lyrics have them is listed, with the matching line. Double-click one to play it with its lyrics. The
  first search reads all your lyrics once (you can already search while it does); later searches start at once.
- **Desktop lyrics:** click **On desktop** on the Lyrics page (or press Ctrl+Shift+L). The current line, the
  next line and the translation float over everything on your desktop, readable on any wallpaper. Drag it where you
  want, scroll the mouse wheel over it to change the size, right-click it for more. **Lock** makes clicks go through
  it; unlock it from the tray icon.

### Finding your way

- **Find anything:** press **Ctrl+K** and type. Songs, albums, artists, playlists and every command in the menus show
  up as you type (letters in order are enough: *dsk lyr* finds *Desktop lyrics*). Enter opens or runs the first one.
- **Artist timeline:** on an artist's page click **Timeline**. All of the artist's albums and EPs are shown along
  the years; the ones you have are in colour, the ones you're missing are faded. Click a faded one to search it on
  Soulseek or add it to your wishlist.
- **When you listen:** the Stats page shows a heatmap of the days and hours you listen most, for the period you
  picked, and your busiest hour.

### Keeping things in place

- **Repair moved songs:** if you move or rename music folders, playlists, favorites and play counts would point
  at the old places. After a scan eozMP says so, and **Library → Repair moved songs...** finds where each song went
  (by its file name and its album and artist folders). Check the suggestions and click **Repair**. Nothing is moved
  or deleted; only eozMP's lists are updated.

### Phone remote

- The phone remote has **Playing**, **Library** and **Queue** tabs. Search your whole library from the phone, open
  albums and artists, play a song (its album keeps playing after it), play it next or add it to the queue, and remove
  songs from the queue. Song files' locations on your PC are never sent to the phone.

## New in 1.4

- **Errors are logged, not fatal.** If something unexpected goes wrong, eozMP shows a short message and writes the
  details to `.simple_music_player_crash.log` in your user folder instead of closing. Send that file when you report a bug.
- **Space** plays and pauses. It presses a button only if you got to it with Tab, and it types a space only while
  you are in a text field.
- **Duplicate songs:** copies of a song on another album or disc are no longer ticked for you, and the list shows
  the album. Moved copies keep their folders under `_eozMP duplicates`, with a `moved.json` that says where each came from.
  Playlists, favorites and play counts that pointed at a moved copy now point at the copy you kept.
- **Fix tags and cover** asks before it writes to your files, and Enter no longer applies it.
- **Soulseek downloads** are sorted into Artist / Album folders once the download queue is idle, so an album from
  various artists isn't split while it is still arriving.
- **Phone remote and TV:**
  - Casting no longer leaves the phone remote switched on.
  - A TV that refuses the song gives the sound back to the PC.
  - The volume slider and seeking reach the TV.
  - "Listen on this phone" no longer skips every other song.
- **Restoring a backup** keeps this PC's own mpv folder, phone remote and Soulseek connection settings.

## New in 1.3

### Your language

eozMP speaks **English, Türkçe, Español, Deutsch, Français, Português, Русский, العربية, 中文, हिन्दी, 日本語 and
Bahasa Indonesia**. It starts in your Windows language; change it in **Preferences → General → Language** (eozMP
restarts). Arabic switches the whole window to right-to-left. Song, artist and album names are never translated.
The translations were made by machine (Turkish was checked by hand), so some wording may be a little off.

### Lyrics in your language

On the Lyrics page click **Translate** and pick a language. A smaller translated line appears under every lyric
line, in the lyrics page and the fullscreen player. Each song is translated once and remembered. **Off** hides it.

Translations come from MyMemory, a free service with a daily limit; when it can't (or the limit is reached),
Google Translate steps in. For better and steadier translations, get a free DeepL API key at
[deepl.com/pro-api](https://www.deepl.com/pro-api) (500,000 characters a month) and paste it in
**Connect → DeepL key (for lyric translation)...**: eozMP tells you right away whether the key works. The reading
in Latin letters and word lookup still come from Google.

### Library tools

- **Missing songs:** right-click an album → **Find missing songs...**. eozMP compares it with MusicBrainz, lists
  the songs you don't have and searches them (or the whole album) on Soulseek with one click.
- **Duplicate songs:** **Library → Find duplicate songs...** lists songs you have more than once and keeps the
  best copy. Ticked copies are moved to a `_eozMP duplicates` folder, never deleted.
- **Audio quality check:** **Library → Check audio quality...** listens to about 45 seconds of each file and flags
  MP3s or FLACs that were made from a lower-quality source (for example a "320k" MP3 that is really 128k).
- **Better copies:** in the quality check, or by right-clicking an album, choose **Find a better copy on
  Soulseek...**. eozMP searches for a lossless copy; when it arrives it offers to move the old files aside.
- **Fix tags and cover:** right-click an album → **Fix tags and cover...**. eozMP looks the songs up on
  MusicBrainz and shows the old and new tags side by side; tick what you want and click **Apply** (this changes
  your files). With a free **AcoustID** key (**Connect → AcoustID key**, get one at
  [acoustid.org/new-application](https://acoustid.org/new-application)) it recognises songs by their sound, even
  files with no tags at all.
- **Moods:** the Browse tab has **Calm**, **Energetic** and **Night**, picked from genre tags, the BPM tag and
  (after an audio quality check) how each song sounds.

### Soulseek

- **Wishlist:** can't find something? On the Soulseek page click **Add to wishlist** (or **Soulseek →
  Wishlist...**). While eozMP runs, it searches your wishlist every 20 minutes and tells you when something shows up.
- **Trusted users:** users whose downloads finished for you get a ★ and come first among equal results; users
  whose downloads keep failing get a ⚠.
- **New releases:** every week eozMP checks MusicBrainz for new albums from the artists you play most. They show on
  **Home** under *New from your artists*; click one to search it on Soulseek.

### Phone, TV and Windows

- **Phone remote:** **Connect → Phone remote...**, tick *Turn on the phone remote* and scan the QR code with your
  phone (same Wi-Fi). You get the cover, the current lyric line, play/pause, next, previous, seeking, volume and
  the heart. **Listen on this phone** plays the music on the phone itself while the PC keeps time silently.
  The link contains a secret code, so only devices that scanned it can use it. The link isn't encrypted, so on a
  shared Wi-Fi (a dorm, a café) someone else on that network could pick it up: use the remote on your home network
  and turn it off elsewhere.
- **Play on a TV or speaker:** **Connect → Play on a TV or speaker...** finds smart TVs, Sonos and other DLNA /
  UPnP speakers on your network. Pick one and click **Play there**; pausing, skipping and seeking follow along.
  **Stop casting** brings the music back to the PC. (Chromecast and AirPlay are not supported.)
- **Windows media controls:** the song, the cover and the play/pause/next/previous buttons appear in the Windows
  volume flyout and on the lock screen, and Bluetooth headset buttons work.
- **Last.fm:** **Connect → Last.fm...**. Paste a free Last.fm API key and secret
  ([last.fm/api/account/create](https://www.last.fm/api/account/create)), click **Connect my account**, allow
  eozMP in the browser and click **I allowed it - finish**. Songs are scrobbled after half of them (or 4 minutes)
  was heard; if you're offline they're sent later. Artist pages then show **similar artists**.

### Also new

- **Fluid background:** **Preferences → Audio → Fluid colour background** replaces the fullscreen backdrop with soft
  colours from the cover that move with the music.
- **Repeat this song:** with repeat set to *this song*, **Next** starts the song again instead of skipping it.
- The first rescan after updating is slower than usual because eozMP also reads the BPM tag.

## Making it yours: Preferences

Click **Preferences** in the top menu (or press Ctrl+,). **Apply** shows a change without closing the window.

| Tab | What you can change |
| --- | --- |
| General | Reopen on the song where you stopped, keep playing the next song, show the current lyric line under the song title, keep playing in the tray when you close the window, use the keyboard's media keys, tell me when a new version is out |
| Appearance | Theme (System, Dark, Light), accent color (presets, colors from each album cover, or any custom color by hex code or color picker), corners, spacing, album cover size, how albums look in the left list, fade between pages, app font (Times New Roman, the system font or any font) and text size, mini player opacity |
| Library | Music folders, group featured artists, put collaborations under the first artist, names that should never be split (such as Simon & Garfunkel), ignore "The" when sorting, find missing covers online, save found covers into album folders |
| Lyrics | Style (Album art or Classic), alignment, font, weight, size, brightness of the other lines, fade at the edges, smooth line changes, soft shadow, online lookup, save found lyrics next to songs |
| Audio | Audio engine (Automatic, mpv, VLC or built-in), mpv folder, ReplayGain (Off, Track, Album), output device, exclusive mode, visualizer (Off, Bars, Wave), moving fullscreen background, open the equalizer |
| Soulseek | slskd address, API key and downloads folder, Test connection, default results view and quality filter, free slots only, organizing finished downloads |

## Optional extras: mpv, VLC, equalizer and visualizer

These are optional; eozMP works fully without them.

- **mpv engine (recommended):** with mpv, songs follow each other without a gap (live albums, DJ mixes), and you
  get ReplayGain, a choice of output device, exclusive mode and the equalizer. eozMP needs mpv's
  `libmpv-2.dll`: put it next to `eozMP.exe`, or pick the folder that has it in **Preferences → Audio → mpv folder**.
  With the engine on **Automatic (mpv, then VLC)**, eozMP uses mpv when it finds it.
  - **ReplayGain:** evens out loudness between songs that have ReplayGain tags. **Album** keeps the loud and quiet
    songs of one album as they were mastered; **Track** makes every song about equally loud.
  - **Exclusive mode:** eozMP alone uses the sound device and the sound goes out untouched; other apps are silent
    while eozMP plays.
- **VLC engine:** install VLC from [videolan.org](https://www.videolan.org/) (the normal 64-bit version) and set
  the engine to **VLC**. If VLC can't play on your PC, eozMP switches back to the built-in engine by itself and
  tells you why.
- **Equalizer:** press **EQ** (or Ctrl+E) for a 10-band equalizer with presets. It works with mpv and VLC, and a
  setting sounds the same with both.
- **Visualizer:** in **Preferences → Audio**, choose **Bars** or **Wave**. It shows at the bottom of the lyrics page
  and the fullscreen player. It works with the built-in engine (not VLC).

## Backups, updates and your data

- **Back up:** **Library → Back up eozMP...** saves your settings, playlists, favorites, listening stats and saved
  lyrics into one `.zip` file. Passwords and keys (Soulseek, Last.fm, AcoustID, phone remote) are left out of it.
  **Library → Restore from backup...** loads them back, for example on a new PC. It checks every file first and
  changes nothing if one is broken; your current files are kept next to them as `….before-restore-<time>` copies.
- **Updating:** eozMP asks GitHub once a day whether a new version is out and, if so, offers to open the
  download page (**Help → Check for updates...** asks right away; turn it off in **Preferences → General**).
  Only the public releases page is read; nothing about you or your music is sent. Download the newest
  `eozMP-Setup-<version>.exe` from the [releases](../../releases) and run it: it installs over the old version
  (or download the new source and run `build_exe.bat` again). Your settings, playlists and stats are kept.
- **Your music files** are never changed, except when you allow it: organizing Soulseek downloads, saving lyrics
  next to songs, or saving found covers into album folders.

eozMP keeps its own data in your user folder (`C:\Users\YOURNAME`):

| File or folder | What it holds |
| --- | --- |
| `.simple_music_player.json` | Your settings |
| `.simple_music_player_playlists.json` | Your playlists |
| `.simple_music_player_stats.json` | Favorites and listening stats |
| `.simple_music_player_cache.json` | The library list (makes starting fast) |
| `.simple_music_player_lyrics` | Lyrics found online |
| `.simple_music_player_covers` | Covers found online |
| `.simple_music_player_translations` | Translated lyrics |
| `.simple_music_player_lyrics_index.json` | The words of every song's lyrics, for **Search in lyrics** |
| `.simple_music_player_quality.json` | Audio quality check results |

## Troubleshooting

| Problem | What to do |
| --- | --- |
| `build_exe.bat` says Python was not found | Reinstall Python and tick **Add Python to PATH** on the first screen |
| Blue "Windows protected your PC" box | Click **More info**, then **Run anyway** |
| Songs don't play or there's no sound | Preferences → Audio → set the engine to **Qt (built-in)**; check the volume isn't on Muted |
| The library is empty | Library → Add music folder; then Library → Rescan library |
| An artist is split up or grouped wrongly | Preferences → Library: collaborations, featured artists and the "never split" list |
| No lyrics | Click **Search online**, or **Add manually**; check online lookup is on in Preferences → Lyrics |
| Soulseek: "Can't reach slskd" | Start `slskd.exe` (the black window must stay open) and check the address is `http://localhost:5030` |
| Soulseek: HTTP 401 or 403 | The API key in eozMP doesn't match the `key:` line in `slskd.yml` |
| Soulseek: login rejected | That username is taken; change it in `slskd.yml` and restart slskd |
| Downloads don't show up in the library | Check the downloads folder in Preferences → Soulseek, then Library → Organize downloads now |
| Media keys do nothing | Another app (for example a browser playing music) has them; close it and restart eozMP |
| No visualizer | It needs the built-in engine; if you build it yourself, run `pip install -U PyQt6 numpy` and rebuild |
| The window closed but music still plays | eozMP is in the system tray; right-click its icon → Quit eozMP |

## Keyboard and mouse shortcuts

The same list is inside the app under **Help → Keyboard shortcuts** (F1).

| Action | Shortcut |
| --- | --- |
| Play / pause | Space (when not typing) or Ctrl+P |
| Next / previous song | Ctrl+Right / Ctrl+Left |
| Volume up / down | Ctrl+Up / Ctrl+Down |
| Mute | Ctrl+M |
| Lyrics | Ctrl+L |
| Queue panel | Ctrl+U |
| Search | Ctrl+F |
| Home | Ctrl+H |
| Like / unlike the song | Ctrl+D |
| Equalizer | Ctrl+E |
| Mini player | Ctrl+Shift+M |
| Fullscreen player | F11 |
| Back / forward | Alt+Left / Alt+Right, or the mouse side buttons |
| New playlist | Ctrl+N |
| Preferences | Ctrl+, |
| Close the queue panel, the lyrics or fullscreen | Esc |
| Play / pause, next, previous from anywhere | Your keyboard's media keys |
| Mini player: volume / jump in song / back to full player | Mouse wheel / click the bottom bar / double-click |
| Find anything (songs, albums, artists, commands) | Ctrl+K |
| Search in lyrics | Ctrl+Shift+F |
| Desktop lyrics on / off | Ctrl+Shift+L |
| Lyrics: jump to a line | Click the line |
| Lyrics: look up words, share as a picture, copy | Right-click the line |
