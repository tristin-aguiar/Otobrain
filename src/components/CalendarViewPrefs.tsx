"use client";

import { useEffect } from "react";
import { usePathname, useRouter, useSearchParams } from "next/navigation";

// Remembers the calendar view on this device, and starts phones on the agenda.
export default function CalendarViewPrefs({ view, explicit, hasSaved }: { view: string; explicit: boolean; hasSaved: boolean }) {
  const router = useRouter();
  const path = usePathname();
  const params = useSearchParams();
  useEffect(() => {
    const save = (v: string) => { document.cookie = `cal_view=${v}; path=/calendar; max-age=31536000; samesite=lax`; };
    if (explicit) return save(view);
    if (!hasSaved && window.matchMedia("(max-width: 699px)").matches && view !== "agenda") {
      save("agenda");
      const p = new URLSearchParams(params.toString());
      p.set("view", "agenda");
      router.replace(`${path}?${p.toString()}`);
    }
  }, [view, explicit, hasSaved, path, params, router]);
  return null;
}
