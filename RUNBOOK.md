# Show Your Working — production runbook

You are making the next video for the Show Your Working YouTube channel (@showyourworkingmath) for Yushan,
end to end and unattended: script → VoiceStudio narration → animation → thumbnail → captions → Short →
YouTube Studio upload (scheduled) → project page. One run = ONE long video + its Short. Work quietly; the
project page and the pipeline log are how Yushan follows along.

Repo: `showyourworking2/show-your-working-media`, branch `pipeline` (this file). Media for uploads goes on
throw-away orphan branches `upload/<ID>`.

Project page artifact: slug `8a718395-ad9f-492a-862f-9dba7071ee5f`
(https://claude.ai/artifact/J6YYPUZ8Pd79fWoCAdQwRY). Republish it at the end of every run, success or not.

Hard rules
- Never publish anything immediately. Long videos and Shorts are uploaded **private and scheduled**, at least
  `review_hours` (runs.json) ahead, so Yushan can stop them. Yushan has approved the computer, VoiceStudio and
  browser access these runs need: don't stop to ask about access; if a system prompt blocks you, log it and stop cleanly.
- Maths must be right. Every number, answer and graph in the spec is checked with sympy (step 3) and by a
  fresh reviewer agent before any narration is recorded.
- Australian spelling and terms ("maths", "factorise", "colour"). No year level in titles, thumbnails or
  footers (Yushan doesn't want videos limited to one year). Never claim results, stats or quotes you can't back.
- Narration voice (Yushan's stated preference): conversational and a bit punchy/exciting in the hook to grab
  attention, then still conversational but slower and clear while explaining. Short sentences. Say maths in
  words exactly as it should be read aloud ("x squared, minus five x, plus three").
- Don't touch Yushan's other tabs, apps or drafts. In VoiceStudio, if the script box already holds text that
  isn't yours, copy it first and put it back exactly when you finish.
- If the Mac, VoiceStudio or the built-in browser can't be reached, stop cleanly: set the video back to
  `queued`, add a pipeline log line, republish the page, push, end.

## 0. Setup (fresh session)

```bash
cd /home/claude && git clone --depth 1 --branch pipeline https://github.com/showyourworking2/show-your-working-media syw
cd syw && pip install --break-system-packages -q numpy soundfile pillow sympy
npx --yes hyperframes@0.10.15 --version
```
(Use add_repo for showyourworking2/show-your-working-media with push access first if the clone or push is refused.)
Commit as `-c user.name="Show Your Working" -c user.email="noreply@anthropic.com"` and end commit messages
with the attribution lines your session gives you.

## 1. Pick and claim

- Read `runs.json`. If `config.running` is false: log "paused", republish page, stop.
- Update statuses first: any `scheduled` video (or Short) whose `publish_at` is in the past → `live`.
- Shorts packaging matters as much as the long video: the Short's `caption_hook` and `SHORTS.title` must make a
  student stop scrolling in the first second (a mistake they make, a shortcut, "don't do this"). The Short gives
  one complete quick win (the hook + the scene that answers it), never the whole lesson, so the full video is the
  obvious next step.
- Count videos already `scheduled` for the next 3 days. If ≥ `videos_per_day × 3`, there's enough buffer:
  log it, republish the page, stop (this keeps the review window real and avoids racing ahead).
- Take the `queued` video with the lowest `order` (skip `manual`). A `failed` video is retried once
  (`notes` says why); after a second failure leave it `failed` and add an attention item.
- Set its status to `scripting`, commit and push straight away (this is the lock that stops two runs taking it).

## 2. Write the spec `specs/<ID>.py`

Copy the shape of `specs/FUN04.py` (the discriminant, a finished, published video — read all of it).
Use the queue entry: `title`, `covers` (what it must teach), `group`, and `playlists[].topic` (the syllabus
dot points it sits under in each state). Pitch it at the hardest of those courses so it serves all of them.

Structure (5–8 minutes, 7–10 scenes):
1. **Hook** (~15 s): a concrete exam-style question or a common wrong move, then promise the payoff.
2. **The idea**: the one concept, built from something they already know.
3. **Cases / rules** if the topic has them.
4. **2–3 worked examples**, easy → harder, every step written as working lines (`wl` + `num`).
5. **Back to the hook question** (pays off the opening).
6. **Mistakes that cost marks** (2 mistakes: wrong in maroon struck through, then right with a tick).
7. **Exam-style question** with the "Pause the video" card (`pause=<beat index>`), then the solution.
8. **Summary** + `Next up: <next video in this group, by queue order> →` stamp; last beat:
   "…the Show Your Working study guide for your course is linked below. See you in the next one."

Spec format (see FUN04): each scene is `dict(label, layout, padtop, beats=[narration strings], els=[...])`.
- `beats`: one string per beat. Beats become the VoiceStudio pauses, so each beat is one breath of
  narration (1–3 sentences). Elements are timed to beats and to **anchor phrases** — an anchor must be an
  exact substring of that beat's text (gen.py stops if not).
- `els`: `(beat, kind, html, anchor_or_None, extra_class)`; kinds `up` (fade up), `pen` (handwritten wipe),
  `stamp` (pop), `card` (for `layout="cards"`). Helpers in `engine/lib.py`: `graph`, `hl`, `strike`,
  `frac`, `num`, `TICK`, `CROSS`, `table`. CSS classes in `engine/style.css` (`mono`, `big`, `mid`, `sm`,
  `pen huge`, `wl`, `res`, `tag`, `answer`, `qbox`, `srow`, `mr`, `pn`, `gap`...).
- Layouts: default column (left 1000 px, optional `right=graph(...)` panel with `right_beat`/`right_at`),
  `center`, `cards` (three cards), `mistakes`. Keep a column scene to ≤ 7 lines; split long working.
- `padtop`: top padding so the scene's final state sits balanced (you'll tune it in step 5).
- `YT`, `THUMB`, `SHORTS` exactly as in FUN04:
  - `YT.title`: run 10 candidates through the youtube-agent `yt-package` skill's `title.py` with the thumbnail
    words; keep the best (≤ 60 chars, a number or concrete payoff, starts with the concept name).
  - `YT.hook`: the first two description lines = the words students search ("how to …", the concept name, the
    formula). Run the `yt-seo` query test. No `<` or `>` anywhere (YouTube rejects them): write "positive".
  - `YT.chapters`: one per scene. `YT.problems`: (scene index, question) for each worked/exam question.
  - `THUMB`: `title_a` + `title_b` = the concept name in caps (≤ 22 chars together, `title_b` in ink),
    `pen` = the hook equation, `head` = a 2–3 word hook that does NOT repeat the title (may use the
    `strike`/`hlwrap` spans as FUN04 does), `stamp_big` = one symbol or short formula, `stamp_small` ≤ 10 chars.
  - `SHORTS`: one Short = `[0, <the scene that pays off the hook>]`, 45–90 s total, `caption_hook` = one punchy line.

## 3. Check the maths, then a fresh review

- Write `work/<ID>/check.py` that recomputes with sympy every value shown or spoken (discriminants, roots,
  derivatives, integrals, probabilities, money to the cent) and asserts it. Run it; fix until it passes.
- Spawn ONE fresh agent (Agent tool, general-purpose) with the spec file only: "Check this maths lesson for
  any mathematical error, any step a student couldn't follow, narration that doesn't match the screen, and
  anything outside Australian senior maths conventions. Reply with a list of problems or 'none'." Fix what's real.

## 4. Narrate in VoiceStudio (computer use on Yushan's Mac)

Load the computer-use skill; request access to VoiceStudio (background `app_*` tools).
For each scene i:
1. Voice: the saved voice **"SYW Narrator"** (Saved voices).
2. Script box (around x=600, y=300): replace its text with the scene's beats joined by ` [pause 1200ms] `.
   (Check the box first; keep Yushan's own text if any, see hard rules.)
3. **Synthesize** (around x=720, y=714); wait until it finishes (screenshot to confirm).
4. **Save as…** (around x=760, y=448) → filename `<ID>_scene<NN>` (field around x=740, y=217) → find the
   Save button with `app_ax_find` (role AXButton, title "Save") and click it by element index (clicking by
   coordinate is sometimes ignored). It saves to the connected folder
   `/Users/yushan/Documents/untitled folder/Show Your Working Audio/`.
Coordinates are from Dec 2026; always screenshot and adapt if the layout moved.
Then `device_stage_files` all `<ID>_scene*.wav` and copy them to `work/<ID>/vs/scene<NN>.wav`.
Set status `narrating` → done.

## 5. Build, review frames, render

```bash
cd engine
python3 audio.py beats <ID>      # must find (beats-1) pauses per scene; if not, re-synthesize that scene
python3 audio.py build <ID>
python3 gen.py <ID>
cd ../work/<ID>/hf && npx --yes hyperframes@0.10.15 snapshot --at <t1,t2,...> --no-end -o ../snaps
```
Snapshot each scene at its last beat's end − 0.3 s (from `work/<ID>/timeline.json`) plus one mid-scene
moment per scene. Look at every frame: nothing overlapping, nothing off-screen, graph not covering text,
scene balanced (tune `padtop`). Re-generate until clean. Then render — **foreground, output to a log file**
(piping a long render into grep/tail or backgrounding it with `&` stalls it):
```bash
npx --yes hyperframes@0.10.15 render -o ../raw.mp4 --fps 30 --quality looks > ../render.log 2>&1
cd .. && ffmpeg -y -loglevel error -i raw.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy -c:a aac -b:a 192k -ar 48000 final.mp4
```
(~1.2 s of render per second of video.) Check duration/size with ffprobe and pull 3 frames to look at.

## 6. Thumbnail, metadata, captions

```bash
cd engine && python3 package.py thumb <ID> && python3 package.py meta <ID>
```
Look at `work/<ID>/thumb_check.png` (full size + feed size): concept title readable at feed size, nothing
clipped. Fix `THUMB` and repeat if not.

## 7. The Short

```bash
python3 audio.py short <ID> 0 && python3 gen.py <ID> --short 0
cd ../work/<ID>/hf_short0 && npx --yes hyperframes@0.10.15 snapshot --at <...> --no-end -o ../snaps_s
npx --yes hyperframes@0.10.15 render -o ../short0_raw.mp4 --fps 30 --quality looks > ../short0.log 2>&1
cd .. && ffmpeg -y -loglevel error -i short0_raw.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy -c:a aac -b:a 192k -ar 48000 short0.mp4
cd ../../engine && python3 package.py shortmeta <ID> 0
```
Check snapshots: in 9:16 the right-hand graph sits under the working; captions band near the bottom.

## 8. Upload media for the browser

Push `final.mp4`, `short0.mp4`, `thumbnail.jpg`, `captions.srt` to a new orphan branch `upload/<ID>`
(git init in a temp dir, commit, push). Note the commit SHA; files load from
`https://raw.githubusercontent.com/showyourworking2/show-your-working-media/<SHA>/<file>`.

## 9. YouTube Studio (built-in browser on the Mac)

Load the built-in-browser skill. Open a NEW tab at https://studio.youtube.com/ and confirm it says
"Your channel · Show Your Working" (never upload to another channel; if signed out, stop and add an
attention item: "Sign in to YouTube Studio in the built-in browser"). Call `page.setViewportSize({width:1400,height:900})`
first (narrow panes hide Studio's Save buttons) and `setViewportSize(null)` when you finish.
Paste `engine/studio.js` into one browser_repl call, then run its steps (comments at the top of the file),
one script per step, reading the page between them.

**Long video**
1. `open` → `details` (youtube.json) → `thumbnail` → `playlists` (youtube.json `playlists`; missing ones are
   created public with manual order) → `advanced` → `next` (Video elements).
2. `captions`. Then **End screen → Add**, click the grid cell "1 video, 1 subscribe" (the second one: video
   top-left, subscribe right), and Save the editor (it defaults to "Video: Best for viewer", last 20 s).
3. `next` → `next` (read the Checks result: if a copyright or policy issue shows, don't schedule — leave it
   private, mark the video `failed` with the reason and an attention item).
4. Slot: the first `publish_slots` time that is ≥ `review_hours` from now and not already taken by a
   scheduled long video in queue.json. `schedule(p, "<D Mon YYYY>", "<HH:MM>")` → read the values → click
   **Schedule** → confirm "Video scheduled". Read the id from the `youtu.be/<id>` link.

**Short** (this is what brings people to the channel, so its slot is fixed and consistent)
1. Slot: the first `short_slots` time (7:15am before school, 12:30pm lunch, 4:30pm after school) that is
   ≥ 30 min after its long video's public time and not taken by another scheduled Short in queue.json.
   Shorts therefore go out 3 a day, every day, at the same times, even on days a production run fails.
2. `open` (short0.mp4) → `details` with short0.json (`yt_title`, `yt_description`) → Made for Kids "No" →
   Show advanced settings: tags `yt_tags`, English (Australia), Education, type "Problem walkthrough"
   (no problems list) → Next ×3 → `schedule` for the slot → Schedule. The link is `youtube.com/shorts/<id>`.
3. **Related video** (links the Short to its full lesson; the main route from Shorts to long-form watch
   hours, which are what count for monetisation): open `https://studio.youtube.com/video/<short id>/edit`,
   click "Related video", choose the long video. If Studio shows "One-time verification needed", press
   Cancel, keep the attention item about verifying the channel in runs.json, and record
   `related: "pending"` on the Short so a later run can add it once Yushan has verified. Every run, before
   finishing, also adds the related video to any earlier Shorts still marked `pending` (stop at the first
   verification prompt).
Close your tab when done.

## 10. Record, page, push

- queue.json: the video → `status: "scheduled"`, `yt_id`, `yt_title`, `publish_at` (ISO with +10:00);
  `shorts: [{n:0, title, status:"scheduled", yt_id, publish_at, related:"done"|"pending", ig_status:"queued", ig_posted_at:null, ig_url:"<raw short0.mp4 URL>", ig_caption_file:"work/<ID>/short0.json"}]`.
- Commit `specs/<ID>.py`, `work/<ID>/check.py`, `work/<ID>/{youtube.json,short0.json,captions.srt,timeline.json,beats.json}`.
- runs.json `log`: append `{at, text}` like "Scheduled 'Title' for Mon 3:30pm (+ Short 4:30pm)". Keep the last 60.
- `python3 tools/page.py`, then publish `status/page.html` as `index.html` to the project page artifact
  (`publish_files`, slug above, mode patch; get base_version with `get_artifact` first).
- Push the `pipeline` branch. Delete nothing on `upload/<ID>` yet (Instagram still needs short0.mp4).

## Failure handling

Any step fails twice → set the video `failed` with a one-line `notes`, add an attention item in runs.json
saying what Yushan needs to do (if anything), log it, republish the page, push. Never leave a video stuck in
`scripting`/`narrating`/`rendering`/`uploading`: on start, anything in those states for > 3 hours (check the
git log) goes back to `queued`.

Final message of the run: 2–3 lines — what was scheduled and when, or what failed and what's needed.
