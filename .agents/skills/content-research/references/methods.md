# Research methods

## 1. Metadata: YouTube Data API v3 (official, preferred at scale)

- Free quota: 10,000 units per day by default. `videos.list` costs 1 unit per call (up to 50 IDs); `search.list` costs 100 [verify current quota costs in the API docs].
- Useful fields: `snippet` (title, description, publishedAt, channelId, tags), `statistics` (viewCount, likeCount, commentCount), `contentDetails` (duration as ISO 8601).
- Get a key: Google Cloud Console → enable "YouTube Data API v3" → create an API key. Store it in `.env` as `YOUTUBE_API_KEY`, never in the repo.

```bash
curl -s "https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics,contentDetails&id=VIDEO_ID&key=$YOUTUBE_API_KEY"
```

## 2. Captions, heatmap, chapters: yt-dlp (local, personal analysis)

`scripts/yt_fetch.py` wraps it. Under the hood:

```bash
yt-dlp -J --skip-download URL                       # metadata JSON, incl. chapters and "heatmap" (most replayed) when present
yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs "en.*" --sub-format vtt -o "%(id)s" URL
yt-dlp --flat-playlist -J --playlist-end 30 CHANNEL_URL/videos   # recent uploads with view counts, for outlier scores
```

Notes:
- yt-dlp changes often as YouTube changes. If it breaks, update it (`pip install -U yt-dlp` or `brew upgrade yt-dlp`).
- Auto-captions repeat lines as they roll; the script dedupes them.
- Captions are copyrighted text. Keep them in a gitignored folder. Quote briefly in teardowns.
- Downloading the video itself may violate YouTube's terms. The script never downloads media.

## 3. The outlier score

```
outlier = this video's views / median views of the channel's last ~30 uploads
```

| Score | Read as [C] |
|---|---|
| < 1 | Below the channel's normal |
| 1–2 | Normal |
| 2–5 | Strong. Worth a look. |
| 5+ | Outlier. Study it. |

Caveats: new videos haven't finished accumulating views; Shorts and long-form on the same channel have different baselines (compare like with like); very small channels are noisy.

## 4. Frames

- Ask the user for screenshots at specific timestamps (the hook, the turn, a typical B-roll moment).
- If the user has a file they have rights to (their own video, a licensed asset):
  ```bash
  ffmpeg -i video.mp4 -vf "fps=1/2,scale=480:-1" frames/%04d.jpg   # one frame every 2 s
  ffmpeg -i video.mp4 -vf "select='gt(scene,0.3)',showinfo" -vsync vfr frames/cut_%04d.jpg   # one frame per detected cut
  ```
  The second command also gives an approximate cut count for pacing (cuts per minute).

## 5. Video-capable models

Some models can take a video, or a YouTube URL, as input and describe pacing, visuals and audio together (Google's Gemini API documents YouTube URL input [verify current limits]). Use them as a **research assistant**: ask for timestamped observations only (what's on screen, what's said, what sound plays, when cuts happen). Then you do the interpretation and write the teardown. Spot-check a few timestamps yourself; these models can hallucinate details.

## 6. Other platforms

| Platform | Programmatic access [verify] | Practical method |
|---|---|---|
| TikTok | Research API limited to approved researchers | Manual: user shares links and screen recordings |
| Instagram Reels | No public API for other accounts' content | Manual |
| X | Paid API tiers | Manual for small studies |

## 7. Creator's own analytics (the real gold)

Only the creator can see retention graphs, CTR, and traffic sources for their own videos. Ask for:
- Audience retention graph screenshots for the 3 best and 3 worst videos
- CTR and impressions for the same videos
- The "key moments" view for the intro

Their own data beats any amount of studying other channels for tuning *their* hooks and pacing.

## 8. Research hygiene

- Record the capture date with every view count (views change).
- Link the source URL in every teardown.
- Note sample bias: you're studying winners. Losers with the same moves exist. When you can, compare an outlier with a normal video from the same channel.
