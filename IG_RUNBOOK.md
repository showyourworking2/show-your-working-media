# Show Your Working — Reels runbook (Instagram @show.yourworking)

One run posts ONE Reel. Runs twice a day (`ig_slots` in runs.json). Work quietly.

1. `git clone --depth 1 --branch pipeline https://github.com/showyourworking2/show-your-working-media syw` (add_repo with push if refused).
2. If today is before `config.ig_start` in runs.json, stop. In queue.json, find Shorts with `ig_status: "queued"` whose **long video is already live** (its `publish_at`
   is in the past). Oldest `publish_at` first. Reels go out at the same two times every day (12:23pm, 7:23pm)
   so followers learn when to expect them; there is always a backlog, because videos are made 4 a day. If none: log nothing, stop.
3. Post with Windsor (connector `instagram`, account `17841426130000596`, action `create_video_post`):
   `video_url` = the Short's `ig_url` (raw.githubusercontent.com URL on its `upload/<ID>` branch),
   `caption` = `ig_caption` from the Short's json file, exactly, `share_to_feed: true`.
   If Windsor says the trial or plan has ended, add an attention item "Windsor.ai trial ended: Reels have
   stopped posting until it's renewed", republish the page, stop.
4. Confirm it posted: Windsor `get_data` (instagram, fields media_id, media_permalink, timestamp, media_caption,
   last_3dT). Then set `ig_status: "posted"`, `ig_posted_at`, `ig_permalink`.
5. If the Short's YouTube copy is also live, the `upload/<ID>` branch is no longer needed: delete it
   (`git push origin --delete upload/<ID>`).
6. runs.json log line "Reel posted: <title>", `python3 tools/page.py`, publish `status/page.html` to the project
   page artifact (slug `8a718395-ad9f-492a-862f-9dba7071ee5f`, publish_files mode patch, base_version from get_artifact),
   push the `pipeline` branch.
7. Final message: one line.
