"use client";

import { useEffect, useState } from "react";
import { createClient } from "@/lib/supabase/client";
import { deletePushSubscription, savePushSubscription } from "@/lib/calendar-settings-actions";
import { VAPID_PUBLIC_KEY } from "@/lib/push";

const toKey = (b64: string) => {
  const pad = "=".repeat((4 - (b64.length % 4)) % 4);
  const raw = atob((b64 + pad).replace(/-/g, "+").replace(/_/g, "/"));
  return Uint8Array.from(raw, (c) => c.charCodeAt(0));
};

type State = "loading" | "unsupported" | "install" | "blocked" | "off" | "on";

// Phone and browser notifications for this device.
export default function PushSetup() {
  const [state, setState] = useState<State>("loading");
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState("");

  useEffect(() => {
    (async () => {
      const iOS = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
      const standalone = window.matchMedia("(display-mode: standalone)").matches || (navigator as Navigator & { standalone?: boolean }).standalone === true;
      if (!("serviceWorker" in navigator) || !("PushManager" in window) || !("Notification" in window)) {
        return setState(iOS && !standalone ? "install" : "unsupported");
      }
      if (Notification.permission === "denied") return setState("blocked");
      const reg = await navigator.serviceWorker.getRegistration();
      const sub = await reg?.pushManager.getSubscription();
      setState(sub ? "on" : "off");
    })();
  }, []);

  async function turnOn() {
    setBusy(true);
    setMsg("");
    try {
      // Must come straight from the tap, or iPhones refuse.
      const perm = await Notification.requestPermission();
      if (perm !== "granted") { setState(perm === "denied" ? "blocked" : "off"); return; }
      const reg = (await navigator.serviceWorker.getRegistration()) ?? (await navigator.serviceWorker.register("/sw.js"));
      await navigator.serviceWorker.ready;
      const sub = await reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: toKey(VAPID_PUBLIC_KEY) });
      await savePushSubscription(sub.toJSON() as { endpoint: string; keys: { p256dh: string; auth: string } }, navigator.userAgent);
      setState("on");
    } catch {
      setMsg("Couldn't turn on notifications on this device. Try again.");
    } finally {
      setBusy(false);
    }
  }

  async function turnOff() {
    setBusy(true);
    const reg = await navigator.serviceWorker.getRegistration();
    const sub = await reg?.pushManager.getSubscription();
    if (sub) {
      await deletePushSubscription(sub.endpoint);
      await sub.unsubscribe();
    }
    setState("off");
    setBusy(false);
  }

  async function test() {
    setBusy(true);
    setMsg("");
    const { error } = await createClient().functions.invoke("send-reminders", { body: { test: true } });
    setMsg(error ? "The test didn't go through. Reminders may not be set up on the server yet." : "Test sent. It should arrive within a minute.");
    setBusy(false);
  }

  return (
    <div className="stack" style={{ gap: 8 }}>
      {state === "loading" && <span className="small muted">Checking this device…</span>}
      {state === "install" && (
        <p className="small" style={{ margin: 0 }}>
          On iPhone, add Otobrain to your Home Screen first: tap <b>Share</b>, then <b>Add to Home Screen</b>. Open Otobrain from the new icon and come back here. Needs iOS 16.4 or later.
        </p>
      )}
      {state === "unsupported" && <p className="small muted" style={{ margin: 0 }}>This browser can&apos;t show notifications. Email reminders still work.</p>}
      {state === "blocked" && <p className="small" style={{ margin: 0 }}>Notifications are blocked for Otobrain. Allow them in your phone or browser settings, then reload this page.</p>}
      {state === "off" && <button type="button" className="btn" onClick={turnOn} disabled={busy} style={{ alignSelf: "flex-start" }}>Turn on for this device</button>}
      {state === "on" && (
        <div className="row" style={{ gap: 8 }}>
          <span className="tag tag-shared">On for this device</span>
          <button type="button" className="btn btn-sm" onClick={test} disabled={busy}>Send a test</button>
          <button type="button" className="btn btn-sm" onClick={turnOff} disabled={busy}>Turn off</button>
        </div>
      )}
      {msg && <span className="small" role="status">{msg}</span>}
    </div>
  );
}
