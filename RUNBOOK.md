# Show Your Working — production runbook

You make videos for the Show Your Working YouTube channel (@showyourworkingmath) for Yushan, unattended:
script → VoiceStudio narration → animation → thumbnail → captions → Short → YouTube Studio upload (published
straight to public) → Command Centre. Work quietly; the pipeline log is how Yushan follows along.

**Three scheduled tasks share this runbook** (set up 6–7 Dec 2026 to save usage):
- **Script run** ("SYW: write scripts", strongest model, cloud only, no Mac): steps 0–3 only. Writes and checks
  specs until there are `scripted_buffer` (runs.json) videos with status `scripted`, at most `scripts_per_run`
  per run. Each finished spec → status `scripted`. Then step 10's page + push.
- **Production run** ("SYW: make the next video", cheaper model, needs the Mac): steps 0, 1b, 4–8 and 10a for
  `videos_per_run` (runs.json) `scripted` videos, one after another. It does NOT upload: each finished video
  ends as status `rendered` (ready to upload) with its media on `upload/<ID>`. Skip step 9 even if the
  task's prompt says "4–10" (changed 7 Dec 2026, Yushan: "all the uploads are done together each day").
  Never writes or changes the maths in a
  spec: if a spec looks wrong, set it back to `queued` with a note and skip it. Layout-only fixes (padtop,
  graph size, a `hidev` class) are fine.
- **Upload run** ("SYW: upload videos", once a day at `config.upload_time` = 4:43pm, needs the Mac): steps 0, 1c, 9
  and 10b. One YouTube Studio session uploads every `rendered` video (oldest `order` first, at most
  `videos_per_day`) and its Short, each **scheduled** for the next free `publish_slots` time
  (5:30, 6:30, 7:30, 8:30pm Brisbane), the Short 5 minutes after its video.
**Retry cadence (13 Dec 2026, Yushan: run unattended, retry every 2 hours after a usage limit).** Every task now fires every 2 hours
(`run_times` 08:17-16:17, `script_run_times` 05:43-15:43, upload 16:43 and a 18:43 retry) and is idempotent, so a run that died on a usage
limit or a sleeping Mac is simply redone by the next one. Quota rules that keep usage low: a Script run stops at once if `scripted_buffer` videos
are already `scripted`; a Production run stops at once if `videos_per_day` videos are already `rendered` (waiting for the evening upload) and
otherwise makes at most `videos_per_run` while `rendered` stays below `videos_per_day`; an Upload run with no `rendered` video stops at once.
A claim (`narrating`/`scripting`/`uploading`) left over from an earlier run for more than 3 hours is dead: reset it (`narrating`→`scripted`,
`scripting`→`queued`, `uploading`→`rendered`) before picking. Pace: `videos_per_day` = 4 public per day in `order`.
Save usage everywhere: don't print big files or page snapshots you don't need, read only the lines you need,
and prefer one script/batch over many small calls.

Repo: `showyourworking2/show-your-working-media`, branch `pipeline` (this file). Media for uploads goes on
throw-away orphan branches `upload/<ID>`.

**Command Centre (slug `c5678a2a-7822-4aa2-aa23-a1cc4f075736`, https://claude.ai/artifact/RNq26bKXUdcuBDTwEB1veZ) is the ONLY artifact updated
(Yushan, 13 Dec 2026: "update it each time"). The old project page (slug `8a718395-...`) is frozen: never update it. At the END of every
run that changed `queue.json` (script, production, upload and Reel runs; success or not), after pushing `pipeline`:
```bash
cd /home/claude/syw && python3 tools/cc_data.py            # writes status/vd.json from queue.json
mkdir -p /home/claude/show-your-working-media/cc && cp status/vd.json /home/claude/show-your-working-media/cc/vd.json
```
then `get_artifact` for the slug above and `publish_files` with `files: [{as: "vd.json", path: "/home/claude/show-your-working-media/cc/vd.json"}]`,
`mode: "patch"`, `base_version` from get_artifact (publish_files can only read files under the working folder, not /home/claude/syw).
Only vd.json is published; never touch the Command Centre's index.html. Where the steps below say "republish the page", this is that.

## Live tracker (30 Dec 2026, Yushan: "live tracker graphic of what's being done")

The Command Centre's Overview opens with a live tracker. It reads one database document per video, `live/<ID>`, in the same
artifact (slug `c5678a2a-7822-4aa2-aa23-a1cc4f075736`). Script, production and upload runs write to it with the claude-artifacts
`db_write` tool as each step STARTS. The page updates by itself, so nothing is published for this.
```
db_write slug=<slug> ops=[{op:"merge", path:"live/SFG01", ifVersion:<n>, data:{title:"Partial fractions", stage:"voice",
  state:"working", note:"", updated:"<now>", at:{voice:"<now>"}}}]
```
- `<now>` = `date -u +%FT%TZ`. `ifVersion` = the version your last write or `db_get` of that document returned; leave it out only if the
  document doesn't exist yet. `title` is the plain queue title.
- `stage`: `script` (steps 2-3), `voice` (4), `build` (5-6), `short` (7-8), `upload` (9), `live`.
- `state`: `working` while you do that step; `waiting` when the video is parked for a later run (after scripting: stage `voice`, waiting;
  after 10a: stage `upload`, waiting); `stopped` with a plain one-line `note` if the run stops or fails; `done` with stage `live` and
  `yt_id` once the video is public. A scheduled upload is stage `upload`, `waiting`, until it is public.
- `note` is optional, one short plain line Yushan would understand ("Take 1 of 2"). Clear it with "" at the next step. In a step over 30 minutes,
  write `updated` again, because the tracker says "may have paused" after 45 minutes without one.
- It is only a display: if a write fails, carry on. `queue.json` stays the source of truth.

Hard rules
- Publish straight to public (Yushan, 6 Dec 2026: "No videos need to be private first, all go straight to
  public including the shorts and reels"), via the daily upload run's scheduled evening slots (7 Dec 2026). There is no review window, so the maths check and the fresh review
  in step 3 are the only safety net: never upload a video that hasn't passed both. Yushan has approved the computer, VoiceStudio and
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
  `scripted`, add a pipeline log line, push, end.

## 0. Setup (fresh session)

```bash
cd /home/claude && git clone --depth 1 --branch pipeline https://github.com/showyourworking2/show-your-working-media syw
cd syw && pip install --break-system-packages -q numpy soundfile pillow sympy
npx --yes hyperframes@0.10.15 --version
```
(Use add_repo for showyourworking2/show-your-working-media with push access first if the clone or push is refused.)
Commit as `-c user.name="Show Your Working" -c user.email="noreply@anthropic.com"` and end commit messages
with the attribution lines your session gives you.

## 1. Pick and claim (script run)

- Read `runs.json`. If `config.running` is false: log "paused", stop.
- Update statuses first: any `scheduled` video (or Short) whose `publish_at` is in the past → `live`.
- Shorts packaging matters as much as the long video: the Short's `caption_hook` and `SHORTS.title` must make a
  student stop scrolling in the first second (a mistake they make, a shortcut, "don't do this"). The Short gives
  one complete quick win (the hook + the scene that answers it), never the whole lesson, so the full video is the
  obvious next step.
- Take the `queued` video with the lowest `order` (skip `manual`). A `failed` video is retried once
  (`notes` says why); after a second failure leave it `failed` and add an attention item.
- Set its status to `scripting`, commit and push straight away (this is the lock that stops two runs taking it).
- After step 3 passes: status `scripted`, commit `specs/<ID>.py` + `work/<ID>/check.py`, push. Then the next one,
  until the buffer is full or `scripts_per_run` are done.

## 1b. Pick and claim (production run)

- Read `runs.json`. If `config.running` is false: log "paused", stop.
- Take the `scripted` video with the lowest `order`; set it `narrating`, commit and push (the lock). Do steps
  4–8 and 10a for it, then the next, up to `videos_per_run`. If none are `scripted`, log "no scripts ready", stop.

## 1c. Pick and claim (upload run)

- Read `runs.json`. If `config.running` is false: log "paused", stop.
- Take every `rendered` video (lowest `order` first, at most `videos_per_day`). If none, log "nothing to
  upload", stop. Set them all `uploading`, commit and push (the lock).
- Give each one a publish time: the next `publish_slots` time today that is at least 20 minutes after the
  moment you reach its upload (later slots fill in order; if today's slots are used up or past, use tomorrow's).
  Its Short goes 5 minutes after it. Write the time into the video's notes as you go so a retry reuses it.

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

## 4. Narrate in VoiceStudio (computer use on Yushan's Mac) — as few takes as possible

`cd engine && python3 audio.py script <ID> 3200` writes `work/<ID>/take00.txt`, `take01.txt`… (scenes joined by
` [pause 2500ms] `, beats by ` [pause 1200ms] `) and `takes.json`. 2 takes of ~2,600–2,900 characters each worked
on 7 Dec 2026 (each renders in ~30 s) once no app was full screen; a 5,600-character take didn't go in. If a take
sits on "Generating audio…" for over 2 minutes, cancel it and re-run `audio.py script <ID> 1100` (smaller takes). Batch each take's type + Synthesize, and its
Save-as steps, so each take is ~3 tool calls.
If an action says the window is on another Space and `app_bring_to_current_space` says the current Space is a
full-screen app, Yushan is using an app full screen: VoiceStudio can't be reached (and generation may stall).
Stop cleanly with an attention item: "Don't leave an app in full screen during run times (9:17am, 2:17pm)".

Load the computer-use skill; request access to VoiceStudio (background `app_*` tools). If an action says the
window is on another Space, call `app_bring_to_current_space` once. Use small screenshots (`scale` 0.4).
1. Check once: voice is **"SYW Narrator"**, and read the script box. If it holds text that isn't a SYW script
   (Yushan's own), save it exactly to `work/<ID>/yushan_vs_text.txt` first and put it back at the very end.
2. For each take k: one `app_batch` = [type the take text into the script box (around x=600, y=300, mode
   "replace", overwrite_existing), click **Synthesize** (around x=720, y=714)]. Confirm the type result says the
   text was set (if it says "ineffective" or "not confirmed", stop the batch habit: screenshot and check before
   synthesizing). Wait (~1 s per 150 characters), zoom the "Latest take" strip to confirm the new take, then
   **Save as…** (around x=760, y=448) → filename `<ID>_take<NN>` (field around x=740, y=217) → `app_ax_find`
   (AXButton "Save") → click by element index. It saves to the connected folder
   `/Users/yushan/Documents/untitled folder/Show Your Working Audio/`.
3. `device_stage_files` the `<ID>_take*.wav` files, copy to `work/<ID>/vs/take<NN>.wav`, then
   `python3 audio.py split <ID>` (cuts each take into `vs/scene<NN>.wav` at the long pauses). If it says the
   scene pauses aren't clear, run `audio.py script <ID> 1` (one scene per take) and record again.
If screenshots stop changing or the window refuses input, don't retype blindly: stop cleanly (hard rules).
Coordinates are from Dec 2026; adapt if the layout moved.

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

## 9. YouTube Studio (built-in browser on the Mac) — upload run only

The production run never does this step. The upload run does it once per `rendered` video in the same tab
(load the helper and check the channel once, at the start). BASE comes from the video's `upload_sha`.
**Schedule instead of publishing now:** in 4. use `SYW.toScheduled(p, {date, time})` (read: the schedule shows
that date and time and the button says "Schedule"), then in its own call `SYW.schedule(p)` → "scheduled <link>".
For the Short use `SYW.shortSched(p, SMETA, BASE, WHEN)` then `SYW.schedule(p)`. `toScheduled` was written
before it could be tried on the real Studio UI: if it throws or the read doesn't show the right time, read the
Visibility step's ariaSnapshot (depth 6), fix the helper in `engine/studio.js`, commit the fix, and retry once.
If scheduling still fails, fall back to the old way for that video (`toPublic` + `publish`, public now) and log it.

Load the built-in-browser skill. The whole upload is about 6 browser_repl calls; follow the usage notes at the
top of `engine/studio.js`:
1. One call: load `engine/studio.js` straight from GitHub as its header shows (tab opened on
   studio.youtube.com/robots.txt so no big snapshot prints, then `goto` https://studio.youtube.com/ and eval), `SYW.channelCheck(p)` (must print
   "Show Your Working"; never upload to another channel; if signed out, stop and add an attention item "Sign in
   to YouTube Studio in the built-in browser"), `setViewportSize({width:1400,height:900})`.
2. `SYW.longA(p, META, BASE)` → read: title, description ok, not made for kids, thumb, "playlists ticked: N of N"
   (playlists missing on the channel are created public with manual order). Fix anything MISSING before going on.
3. `SYW.longB(p, META, BASE)` → read: captions published, end screen saved, checks. If a copyright or policy
   issue shows, don't publish: leave it private, mark the video `failed` with the reason and an attention item.
4. `SYW.toScheduled(p, WHEN)` → check the read; then, in its own call, `SYW.schedule(p)` → "scheduled" and the
   `youtu.be/<id>` link. `publish_at` = the scheduled time.
5. Short: `SYW.shortSched(p, SMETA, BASE, WHEN + 5 min)` → read checks + the schedule; then `SYW.schedule(p)` →
   the `youtube.com/shorts/<id>` link. Made for Kids is always "No" (senior maths; Yushan confirmed).
6. **Related video** (links the Short to its full lesson; the main route from Shorts to long-form watch hours):
   `SYW.related(p, SHORT_ID, LONG_TITLE)` → "done", or "pending" while channel verification isn't finished
   (submitted 6 Dec 2026, in review). Record it on the Short. Also retry every earlier Short still `pending`
   (stop at the first "pending").
Finish: `setViewportSize(null)`, close your tab.

**9a. International playlists (15 Dec 2026, Yushan: "make it so the new uploads know these playlists").** Four extra public playlists exist on the channel
(GCSE Maths; A-level Maths; IB Maths AA SL; IB Maths AA HL, full names in `catalog/intl_playlists.json`). They are ordinary queue.json playlists
(codes `INT-GCSE`, `INT-AL`, `INT-AASL`, `INT-AAHL`): every video that fits one has an entry in its `playlists` list, so `package.py meta` puts the
playlist in `youtube.json`, `SYW.longA` ticks it, and 9b sorts it. Nothing extra to do per upload. Rules:
- A video is in an international playlist only if listed in `catalog/intl_playlists.json` (sections in syllabus order). If a new video is ever added to
  the queue, or fits a course that it isn't listed under, add its id to the right section there, then run `python3 tools/add_intl_playlists.py` (idempotent,
  rewrites queue.json playlists for those 4 codes only) and commit both files.
- Videos with Australian-only content (money, wages/tax, Australian statistics or measurement examples) are flagged "check Australian examples" in the project doc
  `syw-international-playlists`; leave them where they are unless Yushan says otherwise.
- Not built yet: A-level Further Maths, IB AI SL/HL (need the Specialist and General videos first).

**9b. Playlist order (15 Dec 2026, Yushan: "videos in each playlist in syllabus order").** After the Studio step, put every playlist in syllabus
order: `python3 tools/playlist_order.py` prints the target (queue.json `pos`, then `order`); in the built-in browser run
`SYW.sortPlaylists(p, TARGET, 30000)` (defined at the bottom of `engine/studio.js`, uses the playlist "Move to top" menu) until it prints "all sorted".
Only playlists whose order differs are touched. Scheduled videos only join a playlist's public list once public, so re-run it after they go live.

## 10. Record, page, push

**10a (production run, after step 8):** queue.json: the video → `status: "rendered"`, `upload_sha: "<SHA from
step 8>"`. Commit `specs/<ID>.py`, `work/<ID>/check.py`, `work/<ID>/{youtube.json,short0.json,captions.srt,timeline.json,beats.json}`.
runs.json `log`: "Made '<Title>' (+ Short): ready for today's upload". Then push below (no page).

**10b (upload run, after step 9 for each video):**
- queue.json: the video → `status: "scheduled"`, `yt_id`, `yt_title`, `publish_at` (ISO with +10:00, the scheduled time);
  `shorts: [{n:0, title, status:"scheduled", yt_id, publish_at, related:"done"|"pending", ig_status:"queued", ig_posted_at:null, ig_url:"<raw short0.mp4 URL>", ig_caption_file:"work/<ID>/short0.json"}]`.
  (`scheduled` becomes `live` by itself: step 1 of every run moves past `publish_at` to `live`.) Commit and push
  after each video so a failure later in the run doesn't lose it.
- runs.json `log`: append `{at, text}` like "Scheduled 'Title' for 5:30pm (+ Short 5:35pm)". Keep the last 60.
- Push the `pipeline` branch. Delete nothing on `upload/<ID>` yet (Instagram still needs short0.mp4).

## Failure handling

Any step fails twice → set the video `failed` with a one-line `notes`, add an attention item in runs.json
saying what Yushan needs to do (if anything), log it, push. Never leave a video stuck in
`scripting` for > 3 hours (check the git log) goes back to `queued`; `narrating`/`rendering` for > 3 hours goes
back to `scripted`; `uploading` for > 3 hours goes back to `rendered` (check YouTube Studio first: if it was
already scheduled there, record it instead of uploading it twice).

Final message of the run: 2–3 lines — what was published (titles and links), or what failed and what's needed.
