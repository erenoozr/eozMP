<p align="center">
  <img src="eozMP_logo.png" width="128" alt="eozMP logo">
</p>

<h1 align="center">eozMP</h1>
<p align="center"><i>eren's music player — customize and enjoy your music.</i></p>

<p align="center">
  <a href="../../releases/latest"><b>Download for Windows</b></a> ·
  <a href="MANUAL.md">User Manual</a> ·
  <a href="#features">Features</a> ·
  <a href="#new-in-15">What's new</a>
</p>

eozMP is a free desktop music player for Windows. It turns a folder of music files into a tidy Artist → Album
library with covers and plays it with synced lyrics you can translate, read, search and share. It speaks 12
languages, runs fully on your own PC and never deletes your music.

<img width="1075" height="889" alt="Home page" src="https://github.com/user-attachments/assets/0d0d5050-0438-4dd2-9207-d529d66931b9" />

## New in 1.7.2

- **Your font everywhere:** the font you pick in Preferences now reaches every part of eozMP (some buttons, the
  play bar, the queue panel and desktop lyrics stayed in Times New Roman)
- **One eozMP at a time:** starting it again brings the open window forward instead of opening a second copy that
  could save over your settings, playlists and stats
- **Esc** leaves the lyrics page; **closing** eozMP can no longer freeze with the built-in audio engine
- slskd's web page set up by Setup only opens on this PC

## New in 1.7.1

- **Sharing asks first:** eozMP asks whether to share your songs on Soulseek (*Share my music* / *Don't share*),
  shares only music files (never pictures, documents or other files) and never a whole drive or your home folder
- **Better lyric translations:** paste your own free DeepL key in *Connect → DeepL key*; without one, MyMemory
  translates first and Google steps in when it can't
- **Phone remote:** a longer secret code and a *New code* button that locks out phones that had the old one
  (scan the code again once after updating)
- Setup installs the licenses of eozMP and fpcalc next to them; the Soulseek Guide keeps slskd's key to this PC

## New in 1.7

- **Sharing on Soulseek:** eozMP now shares your music library (your music folders and the slskd downloads
  folder) with other Soulseek users, because Soulseek works when people share. It tells you once before it
  starts; turn it off or add more folders in Preferences > Sharing, which also shows how many files slskd shares

## New in 1.6.2

- **Smoother games and apps:** the full-screen player no longer redraws its moving background while another app
  runs full screen in front of it (on a second monitor it made games stutter); music and lyrics carry on

## New in 1.6.1

- **VLC** keeps working when the first song is damaged (that song is skipped), and frees what it uses
- **Switching engines** right at a gapless song change can't skip a song any more; quitting lets go of everything cleanly
- **Translations:** wrongly machine-translated words (*Play*, *Plays*, *Song*, *Rock*, *Light*/*Dark*...) are fixed
  in all languages

## New in 1.6

Fixes and safety; nothing new to learn.

- **No more crash when quitting** (it happened now and then)
- **Fix tags** really writes WAV, WMA and APE, works on a copy so a failed write can't harm the file, skips the
  song that's playing and lists what it couldn't change
- **Covers:** a `cover.jpg` added later shows after a rescan, one broken picture no longer hides the others, and
  the next song's cover is ready before it starts
- **Turkish tags** from old taggers (þ, ð, ý instead of ş, ğ, ı) are read right on a Turkish Windows
- **Preferences:** a broken or unknown setting can't stop eozMP from opening or get changed behind your back
- **Setup** checks what it downloads, makes the Soulseek keys securely and tells you when a step fails

## New in 1.5.1

A release of fixes; nothing new to learn.

- **Music in any alphabet:** missing songs, new releases, the wishlist and tag fixing work for names in Cyrillic,
  Japanese, Arabic and other scripts (they were all treated as the same name before)
- **Search** ignores case and accents: `istanbul` finds İstanbul, `beyonce` finds Beyoncé
- **Better copies:** only the same song of the same album is moved aside, and playlists, favorites and stats
  follow the copy that stays
- **Backups** no longer hold your keys and passwords (Soulseek, Last.fm, AcoustID, phone remote); after restoring
  on a new PC you log in again
- **Restoring** checks the backup first and changes nothing if a file in it is broken; the files you had are kept
  next to the new ones
- **Lyric translations** that came back incomplete are asked for again instead of staying incomplete
- eozMP tells you when it can't save (full or locked disk), the Soulseek key is hidden in Preferences, and a job
  still running when you quit gets to finish

## New in 1.5

- **Search in lyrics:** type a few words you remember and find every song that has them
- **Desktop lyrics:** the current line floats over everything on your desktop, readable on any wallpaper
- **Share lyrics as a picture:** pick lines, a look and a size (square, story, wide) for a ready-to-post image
- **Reading in Latin letters:** Japanese, Korean, Russian, Arabic, Hindi... lyrics show how they're read
- **Look up words:** right-click a lyric line and click any word for its meaning and reading
- **Find anything with Ctrl+K:** songs, albums, artists, playlists and every command in one search box
- **Artist timeline:** every album along the years, with the ones you're missing faded in
- **When you listen:** a heatmap of the days and hours you listen most
- **Repair moved songs:** playlists, favorites and stats follow your music when you move folders
- **Phone remote library:** search your music, open albums and manage the queue from your phone

## Features

### Your library

- **Artist → Album** with covers, track numbers and years, built from your folders and kept up to date with a quick rescan
- **Collaborations and "feat." songs** filed under the first artist, with a list of names that should never be split (Simon & Garfunkel)
- **Compilations** stay together as one album
- **Missing covers** found online (iTunes, then MusicBrainz / Cover Art Archive) and optionally saved into the album folder
- **Sort** by A-Z, recently added or most played; ignore "The" when sorting
- **Drag and drop** songs, albums and artists onto playlists or the queue
- **Song info** with format, bitrate and file details; **Show in folder** for any song

### Playing

- **Queue panel** that slides in from the side: reorder by dragging, shuffle, clear, play next
- **Shuffle** without repeats until everything has played; **Previous** always goes back to the song you really heard
- **Repeat** all or one; **reopens** where you stopped, in the playlist or album you were in
- **Skips songs that can't be played** (moved, deleted, unplugged drive) instead of stopping
- **Favorites** with one click (Ctrl+D) and smart playlists: Favorites, Most played, Recently added, Recently played
- **Playlists:** create, rename, reorder, drag songs in
- **Mini player:** a small always-on-top window with the lyric line, seek bar and volume
- **Fullscreen player:** big cover and controls on the left, lyrics on the right, over a moving blurred or fluid-colour background

### Sound

- **Three audio engines:** mpv (recommended), VLC or the built-in one, switched on the fly
- **With mpv:** gapless playback, ReplayGain (track or album), choice of output device and exclusive mode
- **10-band equalizer** with presets (mpv and VLC), sounding the same with both
- **Visualizer** with bars or a wave on the lyrics page and in the fullscreen player

### Lyrics

- **Synced lyrics** that follow the song, from `.lrc` / `.txt` files, the song's own tags or lrclib.net; add your own any time
- **Click a line** to jump to that moment
- **Translate** every line into any of 12 languages, shown under the original
- **Reading in Latin letters** for Japanese, Korean, Russian, Arabic, Hindi and other scripts (Cyrillic, Greek, Korean and kana even offline)
- **Look up words:** click any word of a line for its meaning, part of speech and reading
- **Share as a picture:** up to 8 lines on an image with the album cover and colours, in four looks (Blurred cover, Album colours, Midnight, Paper) and three sizes; copy or save as PNG
- **Search in lyrics** (Ctrl+Shift+F) across your whole library, with the matching line
- **Desktop lyrics** (Ctrl+Shift+L): current line, next line and translation over your desktop; drag, resize, lock so clicks go through
- **Styles:** Album art or Classic, alignment, font, size, weight, fade at the edges, smooth line changes, soft shadow

### Discover and browse

- **Home:** recently played, recently added, favorites and new releases from your artists
- **Browse** by genre and decade, and by **mood** (Calm, Energetic, Night)
- **Search** artists, albums and songs as you type; Enter also searches Soulseek
- **Find anything** (Ctrl+K): a command palette for songs, albums, artists, playlists and every menu command
- **Artist pages** with most played songs, similar artists (Last.fm) and an **artist timeline** of every album and EP
- **Listening stats:** listening time, plays, top songs, artists and albums for 7 days, 30 days, this year or all time, and a **heatmap** of when you listen
- **New releases** from the artists you play most, checked weekly on MusicBrainz

### Library tools

- **Missing songs** of an album, compared with MusicBrainz, searched on Soulseek in one click
- **Duplicate finder** that keeps the best copy and moves the others aside (never deletes); playlists and stats follow the copy that stays
- **Audio quality check** that listens to each file and flags fake 320k MP3s and upscaled FLACs
- **Better copies:** search Soulseek for a lossless copy and swap it in when it arrives
- **Fix tags and cover** from MusicBrainz, recognising songs by their sound with AcoustID; shows old and new side by side and asks before writing
- **Repair moved songs:** finds where moved or renamed songs went and points playlists, favorites and stats at them

### Soulseek (optional, you choose it during setup)

- **Search and download** through slskd: single songs, whole albums or an artist's **whole discography**
- **Results grouped by folder** (one folder = one album) with quality, free slots and speed; filters for lossless, MP3 320k+ and free slots
- **Downloads page** with progress, and **finished downloads organized** into Artist / Album folders with their covers, lyrics and extras
- **Wishlist** searched every 20 minutes while eozMP runs; **trusted users** come first
- **One-click installer** that sets up slskd and your Soulseek login for you
- **Shares your songs** on Soulseek if you say yes when it asks (only music files, never other files); turn it off or add folders in Preferences → Sharing

### Phone, TV and Windows

- **Phone remote:** scan a QR code; control playback, volume and seeking, search your library, open albums and artists, play next, add to and edit the queue, or **listen on the phone** itself
- **Play on a TV or speaker** over DLNA / UPnP (smart TVs, Sonos...), with volume and seeking
- **Windows media controls:** song and cover in the volume flyout and on the lock screen; headset and keyboard media keys work anywhere
- **System tray:** keeps playing when you close the window
- **Last.fm** scrobbling (queued while offline) and similar artists

### Make it yours

- **Themes:** System, Dark or Light
- **Accent colour:** presets, any custom colour, or taken from each album cover as it plays
- **Fonts and sizes** for the app and the lyrics, corners, spacing, cover size, page fades
- **12 languages:** English, Türkçe, Español, Deutsch, Français, Português, Русский, العربية (right-to-left), 中文, हिन्दी, 日本語 and Bahasa Indonesia
- **Accessible:** full keyboard use, visible focus, screen-reader names on every control, readable contrast on every accent

### Your data stays safe

- Everything stays on your PC; eozMP has no server and no account
- Your music files are only changed when you ask (organizing downloads, saving lyrics or covers, fixing tags)
- Nothing is ever deleted: duplicates and replaced files are moved aside with a note of where they came from
- Settings are saved safely (a crash can't leave half a file) and damaged files are kept, not overwritten
- **Back up and restore** settings, playlists, favorites, stats and lyrics in one `.zip`
- A mistake in one feature is logged instead of closing the player

<img width="1918" height="1198" alt="Fullscreen player" src="https://github.com/user-attachments/assets/bc772921-a652-45c8-b138-87b9246d7294" />

## Download

Get **`eozMP-Setup-1.7.2.exe`** from the [latest release](../../releases/latest) and double-click it. Setup asks
step by step what to install (eozMP, Soulseek support, VLC for the equalizer, a desktop shortcut) and, if you want
Soulseek, your Soulseek name and password, then sets everything up. No Python needed.
Windows may show a blue *"Windows protected your PC"* box because the app is new and unsigned:
click **More info → Run anyway**.

## How to use it

Everything — first start, the queue, lyrics, fullscreen, **logging in to Soulseek with slskd**, settings,
troubleshooting and every keyboard shortcut — is in the **[User Manual](MANUAL.md)**.

A few shortcuts to start with:

| Action | Shortcut |
| --- | --- |
| Find anything | Ctrl+K |
| Play / pause | Space or Ctrl+P |
| Next / previous song | Ctrl+Right / Ctrl+Left |
| Lyrics | Ctrl+L |
| Search in lyrics | Ctrl+Shift+F |
| Desktop lyrics | Ctrl+Shift+L |
| Queue panel | Ctrl+U |
| Mini player / fullscreen | Ctrl+Shift+M / F11 |
| All shortcuts | F1 |

## Build it yourself

1. Install [Python](https://www.python.org/downloads/) and tick **Add Python to PATH** in the installer.
2. Download this repository (green **Code** button → **Download ZIP**) and extract it.
3. Double-click **`build_exe.bat`**. It installs everything and puts `eozMP.exe` on your Desktop.
4. Optional: with [Inno Setup 6](https://jrsoftware.org/isdl.php) installed, **`build_setup.bat`** builds the
   installer too (it downloads slskd and fpcalc once).

Or run it straight from the source:

```
pip install -r requirements.txt
python musicplayer.py
```

The tests run with `python -m unittest discover tests`. Translations live in `eozmp_lang.py`, generated by
`tools/make_translations.py` (hand fixes go in `tools/overrides.json`).

## Screenshots

<img width="1062" height="877" alt="Album page" src="https://github.com/user-attachments/assets/aecd3b5f-5e5a-4067-84e3-a015d527d243" />
<img width="1072" height="886" alt="Lyrics" src="https://github.com/user-attachments/assets/d4350764-ed26-418a-a082-f33348372c0e" />
<img width="543" height="210" alt="Mini player" src="https://github.com/user-attachments/assets/cbb69bc0-6f03-4cc5-be0e-f46e4df8fbc4" />
<img width="1070" height="887" alt="Search" src="https://github.com/user-attachments/assets/fa97ecab-344b-452f-af4a-f684c0c0be16" />
<img width="1067" height="959" alt="Soulseek search" src="https://github.com/user-attachments/assets/fb0b1c7f-486f-47d2-8c85-baa722deb36e" />

## Privacy policy

eozMP does not collect anything about you and has no server of its own. It connects only to the services below,
and only for the feature named next to each one:

- **GitHub** (api.github.com): once a day, to see whether a new eozMP version is out. Turn it off in
  *Settings → "Tell me when a new version of eozMP is out"*.
- **lrclib.net**: lyrics of the song you play.
- **MusicBrainz, Cover Art Archive, iTunes Search**: covers, album and artist details, missing songs, new releases
  and the artist timeline.
- **AcoustID**: only when you use *Fix tags* to recognise a song by its sound.
- **Last.fm**: only after you log in to Last.fm in the settings (scrobbling, similar artists).
- **DeepL**: only if you paste your own DeepL key in *Connect → DeepL key*; then it translates the lyrics.
- **MyMemory**, then **Google Translate**: only after you pick a language under *Translate* in the lyrics, turn on
  the reading in Latin letters, or look up a word (choose *Off* to stop). Without a DeepL key MyMemory translates
  first and Google steps in when it can't; the reading and word lookup always come from Google.
- **Soulseek** (through slskd on your own PC): only when you install Soulseek support and search or download.

The phone remote and TV casting work only inside your home network. Settings, playlists and your library stay on
your PC.

## License

eozMP is free software, released under the **GNU General Public License v3.0** (see [LICENSE](LICENSE)).
You can use, change and share it; if you share a changed version, it must stay under the same license with its
source code available. It uses other open-source projects, listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Disclaimer

eozMP is not affiliated with Soulseek, slskd, VLC, Apple, MusicBrainz, AcoustID, Last.fm, Google, DeepL, MyMemory or lrclib. Soulseek is a file-sharing
network: only download music you have the right to download. The software comes with no warranty.
