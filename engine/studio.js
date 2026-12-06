// YouTube Studio upload helpers for browser_repl (built-in browser, signed in to the Show Your Working channel).
// Paste this whole file into one browser_repl call, then call the steps one script at a time, reading the page between them.
// Everything here was worked out on the real Studio UI (Dec 2026). If Studio changes, read the ariaSnapshot and adapt.
//
//   const tab = await browser.tabs.create("https://studio.youtube.com/");   // must show "Your channel / Show Your Working"
//   const p = tab.page;
//   await SYW.open(p, VIDEO_URL);                // VIDEO_URL: raw.githubusercontent.com URL of the mp4
//   await SYW.details(p, META);                  // META: work/<ID>/youtube.json (title, description, tags, problems...)
//   await SYW.thumbnail(p, THUMB_URL);
//   await SYW.playlists(p, META.playlists);      // creates missing playlists (public, manual order)
//   await SYW.advanced(p, META);                 // tags, language, Education category + type + problems
//   await SYW.next(p);                           // -> Video elements
//   await SYW.captions(p, SRT_URL);
//   await SYW.next(p); await SYW.next(p);        // -> Checks -> Visibility (read the Checks result first!)
//   await SYW.schedule(p, "2026-12-07", "3:30 pm");   // or SYW.publishNow(p) when the user asked for that
//   -> returns the video link; read it from the dialog.

var SYW = {
  dlg(p) { return p.locator('ytcp-uploads-dialog'); },
  async pageFile(p, url, name, type) {
    // fetch a public file into the page and remember it as a File (raw.githubusercontent.com allows CORS)
    return await p.evaluate(async ([url, name, type]) => {
      const r = await fetch(url); if (!r.ok) return "HTTP " + r.status;
      const b = await r.blob(); window.__sywFiles = window.__sywFiles || {};
      window.__sywFiles[name] = new File([b], name, { type }); return "ok " + b.size;
    }, [url, name, type]);
  },
  async setInput(p, name, acceptPart) {
    return await p.evaluate(([name, acceptPart]) => {
      const inp = [...document.querySelectorAll('input[type=file]')].find(i => (i.accept || '').includes(acceptPart)) ||
                  [...document.querySelectorAll('input[type=file]')][0];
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
    await p.locator('#textbox[contenteditable]').first().waitFor({ timeout: 25000 });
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
    console.log("title:", await boxes.nth(0).innerText());
    const d = (await boxes.nth(1).innerText()).trim();
    console.log("description ok:", d.length, d.endsWith(meta.description.trim().slice(-20)));
    await p.getByRole("radio", { name: "No, it's not Made for Kids" }).click();
  },
  async thumbnail(p, url) {
    console.log("thumb", await SYW.pageFile(p, url, "thumbnail.jpg", "image/jpeg"));
    console.log(await SYW.setInput(p, "thumbnail.jpg", "image"));
  },
  async playlists(p, names) {
    await p.getByRole("button", { name: "Select", exact: true }).click();
    const pick = p.getByRole("dialog", { name: "Choose playlists" });
    await pick.waitFor();
    await p.waitForTimeout(600);
    for (const n of names) {
      const cb = pick.getByRole("checkbox", { name: n, exact: true });
      if (await cb.count()) { if (!(await cb.isChecked())) await cb.click(); console.log("ticked", n); continue; }
      await pick.getByRole("button", { name: /New playlist|Create playlist/ }).click();
      await p.getByRole("menuitem", { name: "New playlist" }).click();
      const d = p.getByRole("dialog", { name: "Create a new playlist" });
      await d.getByRole("textbox", { name: "Add title" }).fill(n);
      await d.locator('ytcp-dropdown-trigger').filter({ hasText: 'Default video order' }).click();
      await p.getByRole("option", { name: "Manually sorted in YouTube" }).click();
      await d.getByRole("button", { name: "Create" }).click();
      await d.waitFor({ state: "hidden", timeout: 10000 });
      console.log("created", n);
    }
    const checked = await pick.getByRole("checkbox", { checked: true }).count();
    console.log("checked playlists:", checked, "of", names.length);
    await p.getByRole("button", { name: "Done" }).click();
  },
  async advanced(p, meta) {
    await p.getByRole("button", { name: "Show advanced settings" }).click();
    await p.waitForTimeout(500);
    const tb = p.getByRole("textbox", { name: "Tags" });
    await tb.click();
    for (const t of meta.tags) { await p.keyboard.insertText(t); await p.keyboard.press("Enter"); }
    console.log("tag chips:", await SYW.dlg(p).locator('ytcp-chip').count());
    await p.locator('ytcp-dropdown-trigger').filter({ hasText: 'Video language' }).click();
    await p.waitForTimeout(400);
    await p.getByRole("option").filter({ hasText: /^\s*English \(Australia\)/ }).first().click();
    // category: the trigger's accessible name is its current value ("People and blogs")
    const cat = SYW.dlg(p).getByRole("button", { name: /^(People and blogs|Education)$/ }).first();
    if ((await cat.innerText()).trim() !== "Education") {
      await cat.click(); await p.waitForTimeout(400);
      await p.getByRole("option", { name: "Education" }).click(); await p.waitForTimeout(400);
    }
    await SYW.dlg(p).locator('ytcp-dropdown-trigger').filter({ hasText: /^\s*Type/ }).first().click();
    await p.waitForTimeout(400);
    await p.getByText(meta.type || "Concept overview", { exact: true }).filter({ visible: true }).first().click();
    if (meta.problems && meta.problems.length) {
      const pbox = p.getByRole("textbox", { name: /Help learners/ });
      await pbox.click();
      for (let i = 0; i < meta.problems.length; i++) { await p.keyboard.insertText(meta.problems[i]); if (i < meta.problems.length - 1) await p.keyboard.press("Shift+Enter"); }
    }
    console.log("advanced done");
  },
  async next(p) {
    await SYW.dlg(p).getByRole("button", { name: "Next", exact: true }).click();
    await p.waitForTimeout(900);
    const h = await SYW.dlg(p).getByRole("heading", { level: 1 }).allInnerTexts();
    console.log("now on:", h.join(" / "));
  },
  async captions(p, srtUrl) {
    const resp = await p.evaluate(async (url) => {
      const r = await fetch(url); const txt = await r.text();
      const f = new File([txt], "captions.srt", { type: "application/x-subrip" });
      const orig = HTMLInputElement.prototype.click;
      HTMLInputElement.prototype.click = function () {   // answer the native file chooser with our file
        if (this.type === 'file') { const dt = new DataTransfer(); dt.items.add(f); this.files = dt.files;
          this.dispatchEvent(new Event('change', { bubbles: true })); HTMLInputElement.prototype.click = orig; window.__srtIn = true; return; }
        return orig.call(this);
      };
      return txt.length;
    }, srtUrl);
    console.log("srt bytes", resp);
    await SYW.dlg(p).getByRole("button", { name: "Add" }).first().click();       // Subtitles: Add
    await p.getByRole("button", { name: /^Upload file/ }).first().click({ timeout: 15000 });
    await p.getByRole("button", { name: "Continue" }).click();                    // "With timing" is preselected
    await p.waitForTimeout(2500);
    console.log("injected:", await p.evaluate(() => window.__srtIn === true));
    await p.getByRole("dialog", { name: /English/ }).getByRole("button", { name: "Done" }).click();
    await p.getByRole("dialog", { name: "Subtitles" }).waitFor({ state: "hidden", timeout: 20000 });
    console.log("captions published");
  },
  async schedule(p, dateText, time24) {
    // dateText like "7 Dec 2026", time24 like "15:30" (Studio uses the Mac's time zone, GMT+10)
    const dlg = SYW.dlg(p);
    const exp = dlg.getByRole("button", { name: "Click to expand" });
    if (await exp.count()) await exp.first().click();
    await p.waitForTimeout(600);
    await dlg.getByRole("button", { name: /^\d{1,2} [A-Z][a-z]{2} \d{4}$/ }).first().click();
    const dtb = p.getByRole("dialog", { name: "Select date" }).getByRole("textbox");
    await dtb.fill(dateText); await dtb.press("Enter");
    await p.waitForTimeout(500);
    let tb = null;
    for (const c of await dlg.getByRole("textbox").all()) {
      const v = await c.inputValue().catch(() => c.innerText().catch(() => ""));
      if (/^\d{1,2}:\d{2}/.test((v || "").trim())) { tb = c; break; }
    }
    if (!tb) throw new Error("time box not found: read the ariaSnapshot of the Schedule section");
    await tb.click(); await tb.fill(time24); await tb.press("Enter");
    await p.waitForTimeout(600);
    console.log("date shows:", await dlg.getByRole("button", { name: /^\d{1,2} [A-Z][a-z]{2} \d{4}$/ }).first().innerText(), "time:", await tb.inputValue().catch(() => tb.innerText()));
    // Read those two values, then: await SYW.dlg(p).getByRole("button", { name: "Schedule", exact: true }).click();
    // A "Got it" notice may appear first: click it and press Schedule again. Success = dialog "Video scheduled".
  },
  async publishNow(p) {
    await SYW.dlg(p).getByRole("radio", { name: "Public" }).click();
    await SYW.dlg(p).getByRole("button", { name: "Publish" }).click();
    const gotIt = p.getByRole("button", { name: "Got it" });
    if (await gotIt.isVisible().catch(() => false)) { await gotIt.click(); await SYW.dlg(p).getByRole("button", { name: "Publish" }).click(); }
  },
  async link(p) {
    const a = SYW.dlg(p).getByRole("link", { name: /youtu\.be\// }).first();
    return (await a.innerText()).trim();
  },
};
console.log("SYW helpers loaded");
