// YouTube Studio upload helpers for browser_repl (built-in browser, signed in to the Show Your Working channel).
// Worked out on the real Studio UI (Dec 2026). If Studio changes, read the ariaSnapshot and adapt.
//
// Load it without pasting (saves usage): open the tab on a tiny page so no big snapshot is printed, then
//   var tab = await browser.tabs.create("https://studio.youtube.com/robots.txt"); var p = tab.page;
//   await p.goto("https://studio.youtube.com/");
//   (0, eval)(await p.evaluate(async () => (await fetch("https://raw.githubusercontent.com/showyourworking2/show-your-working-media/pipeline/engine/studio.js")).text()));
//   await p.goto("https://studio.youtube.com/"); await SYW.channelCheck(p);   // must print "Show Your Working"
//   await p.setViewportSize({ width: 1400, height: 900 });
// Then each step is ONE call (each fits in browser_repl's 45 s). Read what it prints before the next one.
//   Long video:  await SYW.longA(p, META, BASE)   // upload, title, description, kids, thumbnail, playlists
//                await SYW.longB(p, META, BASE)   // advanced settings, captions, end screen -> Checks result
//                await SYW.toPublic(p)            // Visibility -> Public ticked (does NOT publish)
//                console.log(await SYW.publish(p)) // irreversible: publishes, prints the youtu.be link
//   Short:       await SYW.shortA(p, SMETA, BASE) // upload short0.mp4, details, advanced -> Checks result -> Public ticked
//                console.log(await SYW.publish(p)) // prints the youtube.com/shorts link
//   Related:     await SYW.related(p, SHORT_ID, LONG_TITLE)   // returns "done" or "pending" (verification not finished)
//   Daily upload run (scheduled, not published now): longA, longB, then
//                await SYW.toScheduled(p, {date: "7 Dec 2026", time: "5:30 pm"}); console.log(await SYW.schedule(p))
//                Short: await SYW.shortSched(p, SMETA, BASE, WHEN); console.log(await SYW.schedule(p))
// NOTE: the Studio time field is 24-hour: pass time "17:30", never "5:30 pm". A survey popup ("Help us improve policy checks") can block Next: click No, thanks.
// META = work/<ID>/youtube.json, SMETA = {title: yt_title, description: yt_description, tags: yt_tags,
// type: "Problem walkthrough", problems: []} from short0.json, BASE = raw.githubusercontent.com/.../<SHA>/
// Finish with: await p.setViewportSize(null); await tab.close();

var SYW = {
  dlg(p) { return p.locator('ytcp-uploads-dialog'); },
  async channelCheck(p) {
    const t = await p.locator('body').innerText();
    console.log(/Your channel\s*\n?\s*Show Your Working/.test(t) ? "channel: Show Your Working" : "WRONG CHANNEL OR SIGNED OUT");
  },
  async pageFile(p, url, name, type) {
    return await p.evaluate(async ([url, name, type]) => {
      const r = await fetch(url); if (!r.ok) return "HTTP " + r.status;
      const b = await r.blob(); window.__sywFiles = window.__sywFiles || {};
      window.__sywFiles[name] = new File([b], name, { type }); return "ok " + b.size;
    }, [url, name, type]);
  },
  async setInput(p, name, acceptPart) {
    return await p.evaluate(([name, acceptPart]) => {
      const ins = [...document.querySelectorAll('input[type=file]')];
      const inp = ins.find(i => (i.accept || '').includes(acceptPart)) || ins[0];
      if (!inp) return "no input";
      const dt = new DataTransfer(); dt.items.add(window.__sywFiles[name]); inp.files = dt.files;
      inp.dispatchEvent(new Event('change', { bubbles: true })); return "set " + (inp.accept || '*');
    }, [name, acceptPart]);
  },
  async open(p, videoUrl) {
    await p.getByRole("button", { name: "Upload videos" }).first().click();
    await p.locator('input[type=file]').first().waitFor({ state: "attached", timeout: 8000 });
    console.log("fetch", await SYW.pageFile(p, videoUrl, "video.mp4", "video/mp4"));
    console.log(await SYW.setInput(p, "video.mp4", "video"));
    await SYW.dlg(p).locator('#textbox[contenteditable]').filter({ visible: true }).first().waitFor({ timeout: 25000 });
  },
  async replaceText(p, box, text) {
    await box.click();
    await box.evaluate(el => { const r = document.createRange(); r.selectNodeContents(el); const s = getSelection(); s.removeAllRanges(); s.addRange(r); });
    await p.keyboard.press("Delete");
    const lines = text.split("\n");
    for (let i = 0; i < lines.length; i++) { if (lines[i]) await p.keyboard.insertText(lines[i]); if (i < lines.length - 1) await p.keyboard.press("Shift+Enter"); }
  },
  async details(p, meta) {
    const boxes = SYW.dlg(p).locator('#textbox[contenteditable]');
    await SYW.replaceText(p, boxes.nth(0), meta.title);
    await SYW.replaceText(p, boxes.nth(1), meta.description);
    await p.getByRole("heading", { name: "Details" }).click();   // closes the hashtag suggestion popup
    const d = (await boxes.nth(1).innerText()).trim();
    console.log("title:", await boxes.nth(0).innerText(), "| description ok:", d.endsWith(meta.description.trim().slice(-20)));
    const nk = p.getByRole("radio", { name: "No, it's not Made for Kids" });
    if (!(await nk.isChecked())) await nk.click({ force: true });
    console.log("not made for kids:", await nk.isChecked());
  },
  async playlists(p, names) {
    await p.getByRole("button", { name: "Select", exact: true }).click();
    const pick = p.getByRole("dialog", { name: "Choose playlists" });
    await pick.waitFor(); await p.waitForTimeout(600);
    const sb = pick.getByPlaceholder("Search for a playlist");
    const find = async (n) => { await sb.fill(n.slice(0, 40)); const c = pick.getByRole("checkbox", { name: n, exact: true }).last(); await c.waitFor({ timeout: 6000 }).catch(() => {}); return c; };  // the list filters slowly: wait for the row, not 500 ms
    for (const n of names) {
      const cb = await find(n);
      if (!(await cb.count())) {
        await pick.getByRole("button", { name: /New playlist|Create playlist/ }).click();
        await p.getByRole("menuitem", { name: "New playlist" }).click();
        const d = p.getByRole("dialog", { name: "Create a new playlist" });
        await d.getByRole("textbox", { name: "Add title" }).fill(n);
        await d.locator('ytcp-dropdown-trigger').filter({ hasText: 'Default video order' }).click();
        await p.getByRole("option", { name: "Manually sorted in YouTube" }).click();
        await d.getByRole("button", { name: "Create" }).click();
        await d.waitFor({ state: "hidden", timeout: 10000 }); await p.waitForTimeout(500);
        console.log("created", n);
      }
    }
    // creating a playlist can untick earlier ones, so tick everything at the end (the checkbox's container
    // intercepts normal clicks, hence force)
    for (const n of names) { const cb = await find(n); if (!(await cb.isChecked())) await cb.click({ force: true }); }
    const missing = []; for (const n of names) if (!(await (await find(n)).isChecked())) missing.push(n);
    await sb.fill("");
    console.log("playlists ticked:", names.length - missing.length, "of", names.length, missing.length ? "MISSING " + missing.join(" | ") : "");
    await p.getByRole("button", { name: "Done" }).click();
  },
  async advanced(p, meta) {
    await p.getByRole("button", { name: "Show advanced settings" }).click();
    await p.waitForTimeout(500);
    await p.getByRole("textbox", { name: "Tags" }).click();
    for (const t of meta.tags) { await p.keyboard.insertText(t); await p.keyboard.press("Enter"); }
    await p.locator('ytcp-dropdown-trigger').filter({ hasText: 'Video language' }).click();
    await p.waitForTimeout(400);
    await p.getByRole("option").filter({ hasText: /^\s*English \(Australia\)/ }).first().click();
    const cat = SYW.dlg(p).getByRole("button", { name: /^(People and blogs|Education)$/ }).first();
    if ((await cat.innerText()).trim() !== "Education") {
      await cat.click(); await p.waitForTimeout(400);
      await p.getByRole("option", { name: "Education" }).click(); await p.waitForTimeout(400);
    }
    await SYW.dlg(p).locator('ytcp-dropdown-trigger').filter({ hasText: /^\s*Type/ }).first().click();
    await p.waitForTimeout(400);
    await p.getByText(meta.type || "Concept overview", { exact: true }).filter({ visible: true }).first().click();
    if (meta.problems && meta.problems.length) {
      await p.getByRole("textbox", { name: /Help learners/ }).click();
      for (let i = 0; i < meta.problems.length; i++) { await p.keyboard.insertText(meta.problems[i]); if (i < meta.problems.length - 1) await p.keyboard.press("Shift+Enter"); }
    }
    console.log("advanced: tags", await SYW.dlg(p).locator('ytcp-chip').count());
  },
  async next(p) {
    await SYW.dlg(p).getByRole("button", { name: "Next", exact: true }).click();
    await p.waitForTimeout(900);
  },
  async captions(p, srtUrl) {
    await p.evaluate(async (url) => {
      const txt = await (await fetch(url)).text();
      const f = new File([txt], "captions.srt", { type: "application/x-subrip" });
      const orig = HTMLInputElement.prototype.click;
      HTMLInputElement.prototype.click = function () {   // answer the native file chooser with our file
        if (this.type === 'file') { const dt = new DataTransfer(); dt.items.add(f); this.files = dt.files;
          this.dispatchEvent(new Event('change', { bubbles: true })); HTMLInputElement.prototype.click = orig; window.__srtIn = true; return; }
        return orig.call(this);
      };
    }, srtUrl);
    await SYW.dlg(p).getByRole("button", { name: "Add" }).first().click();   // Subtitles: Add (first Add on Video elements)
    await p.getByRole("button", { name: /^Upload file/ }).first().click({ timeout: 15000 });
    await p.getByRole("button", { name: "Continue" }).click();
    await p.waitForTimeout(2500);
    await p.getByRole("dialog", { name: /English/ }).getByRole("button", { name: "Done" }).click();
    await p.getByRole("dialog", { name: "Subtitles" }).waitFor({ state: "hidden", timeout: 20000 });
    console.log("captions:", await p.evaluate(() => window.__srtIn === true) ? "published" : "NOT injected");
  },
  async endScreen(p) {
    // wait until no subtitles editor is open, then the first exact "Add" on Video elements is End screen's
    await p.getByRole("dialog", { name: /English/ }).waitFor({ state: "hidden", timeout: 15000 }).catch(() => {});
    await p.waitForTimeout(1500);
    await SYW.dlg(p).getByRole("button", { name: "Add", exact: true }).first().click();
    await p.getByRole("gridcell", { name: "1 video, 1 subscribe" }).filter({ visible: true }).first().click({ timeout: 15000 });
    await p.waitForTimeout(1200);
    await p.getByRole("button", { name: "Save", exact: true }).filter({ visible: true }).first().click();
    await p.waitForTimeout(2500);
    console.log("end screen:", (await SYW.dlg(p).innerText()).includes("End screen") ? "saved" : "check");
  },
  async checks(p) {
    await p.waitForFunction(() => { const d = document.querySelector('ytcp-uploads-dialog'); return d && !/Checking if your video|Checks will not be run until/.test(d.innerText); }, null, { timeout: 40000 }).catch(() => {});
    const t = await SYW.dlg(p).innerText(); const i = t.indexOf("Copyright");
    if (/Checking if your video/.test(t)) console.log("checks: STILL RUNNING - before publish, wait for 'Checks complete' in the dialog footer");
    console.log("checks:", t.slice(i, i + 60).replace(/\n/g, " "));
  },
  async longA(p, meta, base) {
    await SYW.open(p, base + "final.mp4");
    await SYW.details(p, meta);
    console.log("thumb", await SYW.pageFile(p, base + "thumbnail.jpg", "thumbnail.jpg", "image/jpeg"), await SYW.setInput(p, "thumbnail.jpg", "image"));
    await SYW.playlists(p, meta.playlists);
  },
  async longB(p, meta, base) {
    await SYW.advanced(p, meta);
    await SYW.next(p);                 // -> Video elements
    await SYW.captions(p, base + "captions.srt");
    await SYW.endScreen(p);
    await SYW.next(p);                 // -> Checks
    await SYW.checks(p);               // if a copyright or policy issue shows: don't publish (runbook step 9)
  },
  async toPublic(p) {
    await SYW.next(p);                 // -> Visibility
    const pub = SYW.dlg(p).getByRole("radio", { name: "Public" });
    await pub.click();
    console.log("public ticked:", await pub.isChecked(), "| link:", await SYW.dlg(p).getByRole("link", { name: /youtu\.be\/|youtube\.com\/shorts\// }).first().innerText().catch(() => "?"));
  },
  // Daily upload run: schedule instead of publishing now. when = {date: "7 Dec 2026", time: "5:30 pm"} in Brisbane time
  // (the channel's time zone). NOT YET RUN ON THE REAL UI (written 7 Dec 2026): if a step throws, read
  // SYW.dlg(p).ariaSnapshot({depth: 6}) on the Visibility step, fix this helper, commit the fix to the pipeline branch.
  async toScheduled(p, when) {
    await SYW.next(p);                 // -> Visibility
    const d = SYW.dlg(p);
    const expand = d.locator('#second-container-expand-button, #schedule-radio-button').first();
    if (await expand.count()) await expand.click(); else await d.getByText("Schedule", { exact: true }).first().click();
    await p.waitForTimeout(600);
    await d.locator('#datepicker-trigger, ytcp-text-dropdown-trigger#datepicker-trigger').first().click();
    const dateIn = p.locator('ytcp-date-picker input, tp-yt-paper-dialog input[aria-label*="date" i]').filter({ visible: true }).first();
    await dateIn.fill(when.date); await dateIn.press("Enter");
    await p.waitForTimeout(500);
    const timeIn = d.locator('#time-of-day-container input, ytcp-form-input-container#time-of-day-container input').first();
    await timeIn.click(); await timeIn.fill(when.time); await timeIn.press("Enter");
    await p.waitForTimeout(500);
    const shown = await d.locator('ytcp-datetime-picker, #schedule-container, #second-container').first().innerText().catch(() => "?");
    const btn = await d.locator('#done-button').innerText().catch(() => "?");
    console.log("schedule shows:", shown.replace(/\s+/g, " ").slice(0, 120), "| button:", btn.trim(), "| link:",
      await d.getByRole("link", { name: /youtu\.be\/|youtube\.com\/shorts\// }).first().innerText().catch(() => "?"));
  },
  async schedule(p) {   // irreversible once the time arrives: confirms the schedule, prints the link
    await SYW.dlg(p).locator('#done-button').click();
    await p.waitForTimeout(1500);
    const gotIt = p.getByRole("button", { name: "Got it" });
    if (await gotIt.isVisible().catch(() => false)) { await gotIt.click(); await SYW.dlg(p).locator('#done-button').click(); }
    const done = p.getByRole("dialog").filter({ hasText: /Video scheduled|Video published/ }).filter({ visible: true });
    await done.waitFor({ timeout: 20000 });
    const t = await done.innerText();
    const link = t.match(/https:\/\/(youtu\.be|youtube\.com\/shorts)\/[A-Za-z0-9_-]+/);
    await done.getByRole("button", { name: "Close" }).last().click().catch(() => {});
    return (/scheduled/i.test(t) ? "scheduled " : "PUBLISHED NOW (not scheduled) ") + (link ? link[0] : "(link not read)");
  },
  async shortSched(p, meta, base, when) {   // like shortA, but scheduled
    await SYW.open(p, base + "short0.mp4");
    await SYW.details(p, meta);
    await SYW.advanced(p, meta);
    await SYW.next(p); await SYW.next(p);   // -> Checks
    await SYW.checks(p);
    await SYW.toScheduled(p, when);
  },
  async shortA(p, meta, base) {
    await SYW.open(p, base + "short0.mp4");
    await SYW.details(p, meta);
    await SYW.advanced(p, meta);
    await SYW.next(p); await SYW.next(p);   // -> Checks
    await SYW.checks(p);
    await SYW.toPublic(p);
  },
  async publish(p) {   // irreversible
    await SYW.dlg(p).getByRole("button", { name: "Publish" }).click();
    await p.waitForTimeout(1500);
    const gotIt = p.getByRole("button", { name: "Got it" });
    if (await gotIt.isVisible().catch(() => false)) { await gotIt.click(); await SYW.dlg(p).getByRole("button", { name: "Publish" }).click(); }
    const done = p.getByRole("dialog").filter({ hasText: "Video published" }).filter({ visible: true });
    await done.waitFor({ timeout: 20000 });
    const link = (await done.innerText()).match(/https:\/\/(youtu\.be|youtube\.com\/shorts)\/[A-Za-z0-9_-]+/);
    await done.getByRole("button", { name: "Close" }).last().click().catch(() => {});
    return link ? link[0] : "published (link not read)";
  },
  async related(p, shortId, longTitle) {   // the picker lists PUBLIC videos only: for a scheduled long video run this after it goes live
    await p.goto(`https://studio.youtube.com/video/${shortId}/edit`);
    await p.getByText("Related video", { exact: true }).filter({ visible: true }).first().click({ timeout: 12000 });
    const box = p.getByPlaceholder("Search your videos").filter({ visible: true }).first();
    try { await box.waitFor({ timeout: 8000 }); } catch (e) {
      if (/One-time verification needed|verification in review/i.test(await p.locator('body').innerText())) return "pending";
      throw e;
    }
    await box.fill(longTitle.replace(/[^\w :]/g, " ").slice(0, 40));
    const card = p.getByRole("dialog").filter({ visible: true }).getByText(longTitle, { exact: true }).filter({ visible: true }).first();
    try { await card.click({ timeout: 10000 }); } catch (e) { return "pending"; }   // not public yet
    await p.waitForTimeout(800);
    await p.getByRole("button", { name: "Save", exact: true }).filter({ visible: true }).first().click();
    await p.waitForFunction(() => /Changes saved/i.test(document.body.innerText), null, { timeout: 8000 });
    return "done";
  },
};
console.log("SYW helpers loaded");

// Playlist order (added 15 Dec 2026). Playlists are "Manually sorted", so new videos land wherever YouTube puts them. To put every
// playlist in syllabus order: python3 tools/playlist_order.py gives TARGET {playlistName: [videoIds in order]}; in the built-in browser
// (youtube.com tab, signed in as the channel) run SYW.sortPlaylists(p, TARGET, ms) repeatedly until it prints "all sorted".
// It reads each playlist, then uses the per-video "Move to top" menu on the first k items in reverse (k = fewest moves).
SYW.playlistIds = async function (p) {
  await p.goto("https://www.youtube.com/@showyourworkingmath/playlists");
  await p.waitForFunction(() => document.querySelectorAll('a[href*="list="]').length > 3, null, { timeout: 20000 }).catch(() => {});
  for (let i = 0; i < 10; i++) { await p.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight)); await p.waitForTimeout(500); }
  const ids = await p.evaluate(() => [...new Set([...document.querySelectorAll('a[href*="list="]')].map(a => a.getAttribute('href').match(/list=([\w-]+)/)[1]))].filter(i => i.length > 3));
  return await p.evaluate(async (ids) => { const o = {}; await Promise.all(ids.map(async id => { const t = await (await fetch("/playlist?list=" + id)).text(); const d = JSON.parse(t.match(/var ytInitialData = (\{.*?\});<\/script>/s)[1]); o[d.metadata.playlistMetadataRenderer.title] = id; })); return o; }, ids);
};
SYW.playlistOrder = (p, id) => p.evaluate(async (id) => { const t = await (await fetch("/playlist?list=" + id)).text(); const d = JSON.parse(t.match(/var ytInitialData = (\{.*?\});<\/script>/s)[1]); const v = []; const w = o => { if (!o || typeof o !== 'object') return; if (o.playlistVideoRenderer) { v.push(o.playlistVideoRenderer.videoId); return; } for (const k in o) w(o[k]); }; w(d); return v; }, id);
SYW.moveTop = async function (p, vid) {
  const row = p.locator("ytd-playlist-video-renderer").filter({ has: p.locator('a[href*="v=' + vid + '&"]') }).first();
  await row.scrollIntoViewIfNeeded(); await row.hover();
  await row.getByRole("button", { name: "Action menu" }).click();
  await p.locator("tp-yt-paper-item").filter({ hasText: "Move to top" }).first().click();
  await p.waitForTimeout(800);
};
SYW.sortPlaylists = async function (p, target, ms) {
  const t0 = Date.now(); ms = ms || 30000; SYW._ids = SYW._ids || await SYW.playlistIds(p);
  for (const [name, want] of Object.entries(target)) {
    if (Date.now() - t0 > ms) { console.log("more to do: run again"); return; }
    const id = SYW._ids[name]; if (!id) { console.log("no playlist named", name); continue; }
    const cur = (await SYW.playlistOrder(p, id)).filter(v => want.includes(v));
    if (cur.join() === want.join()) continue;
    const pos = Object.fromEntries(cur.map((v, i) => [v, i])); let k = 0;
    for (; k <= want.length; k++) { const tail = want.slice(k); if (tail.every((v, i) => i == 0 || pos[tail[i - 1]] < pos[v])) break; }
    await p.goto("https://www.youtube.com/playlist?list=" + id); await p.locator("ytd-playlist-video-renderer").first().waitFor({ timeout: 10000 });
    for (const v of want.slice(0, k).reverse()) await SYW.moveTop(p, v);
    console.log("sorted", name, k, "moves");
  }
  console.log("all sorted");
};

// Faster playlist sort (2 Jan 2027, sorted 59 playlists in about 8 minutes). SYW.sortPlaylists above can stall because a YouTube page does not
// load while the browser pane is hidden: take tab.screenshot({scale: 0.1}) after goto until rows appear. Then start SYW.sortJob in the page; it
// keeps running between browser_repl calls (about 1.5 s a move), so 4 tabs can work at once. Poll window.__job until .end ("ok" or "ERR ...").
//   await p.goto("https://www.youtube.com/playlist?list=" + ID); await tab.screenshot({scale: 0.1}) (repeat until rows load)
//   await p.evaluate(SYW.sortJob, TARGET[name]);
// A playlist in "Date published" order fails its first move with "not moved", which also switches it to Manual: reload and run it again.
// Only the first 100 rows load, so longer playlists (A-level, IB AA HL) need scrolling to the end first. Not tried yet.
SYW.sortJob = (want) => { window.__job = { done: 0 }; (async () => {
  const S = ms => new Promise(r => setTimeout(r, ms));
  const rows = () => [...document.querySelectorAll("ytd-playlist-video-renderer")], vid = r => (r.querySelector('a[href*="v="]').href.match(/v=([\w-]+)/) || [])[1];
  const until = async (f, ms) => { const t = Date.now(); let x; while (!(x = f()) && Date.now() - t < ms) await S(60); return x; };
  const cur = rows().map(vid).filter(v => want.includes(v)), ww = want.filter(v => cur.includes(v)), pos = Object.fromEntries(cur.map((v, i) => [v, i]));
  let k = 0; for (; k <= ww.length; k++) { const t = ww.slice(k); if (t.every((v, i) => i == 0 || pos[t[i - 1]] < pos[v])) break; }
  window.__job.k = k;
  for (const v of ww.slice(0, k).reverse()) {
    if (vid(rows()[0]) !== v) {
      const r = rows().find(r => vid(r) === v); r.scrollIntoView({ block: "center" }); r.querySelector('#menu button, button[aria-label="Action menu"]').click();
      const it = await until(() => [...document.querySelectorAll("tp-yt-paper-item, yt-list-item-view-model")].find(e => /Move to top/.test(e.innerText) && e.offsetParent), 6000);
      if (!it) throw "no menu " + v; it.click(); if (!await until(() => vid(rows()[0]) === v, 8000)) throw "not moved " + v; await S(300);
    }
    window.__job.done++;
  }
  window.__job.end = "ok"; })().catch(e => window.__job.end = "ERR " + e); };
