"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { UrgencyDotClient } from "./UrgencyDotClient";

type Recent = { slug: string; title: string; urgency?: string };
const KEY = "recent-guides";

function readRecent(): Recent[] {
  try {
    return JSON.parse(localStorage.getItem(KEY) || "[]");
  } catch {
    return [];
  }
}

// On a guide page: remember it as recently opened (on this device only), and
// open a collapsed section when someone jumps to it from the section bar.
export function GuideClientHelpers({ slug, title, urgency }: Recent) {
  useEffect(() => {
    const list = [{ slug, title, urgency }, ...readRecent().filter((r) => r.slug !== slug)].slice(0, 5);
    localStorage.setItem(KEY, JSON.stringify(list));
  }, [slug, title, urgency]);

  useEffect(() => {
    const openTarget = () => {
      const id = decodeURIComponent(location.hash.slice(1));
      if (!id) return;
      const el = document.getElementById(id);
      if (!el) return;
      if (el instanceof HTMLDetailsElement) el.open = true;
      const parent = el.closest("details");
      if (parent && !parent.open) parent.open = true;
      if (id.startsWith("src-")) el.scrollIntoView({ block: "center", behavior: "smooth" });
    };
    openTarget();
    window.addEventListener("hashchange", openTarget);
    return () => window.removeEventListener("hashchange", openTarget);
  }, []);
  return null;
}

// On the home screen: the last few guides opened on this device.
export function RecentGuides() {
  const [list, setList] = useState<Recent[] | null>(null);
  useEffect(() => setList(readRecent()), []);
  if (!list || list.length === 0) return null;
  return (
    <section className="home-block" aria-label="Recently opened">
      <h2 className="group-title">Recently opened</h2>
      <ul className="list-rows">
        {list.map((r) => (
          <li key={r.slug}>
            <Link href={`/consult-guides/${r.slug}`} className="list-row">
              <UrgencyDotClient urgency={r.urgency} />
              <span className="list-row-title">{r.title}</span>
              <span className="list-row-meta"><span aria-hidden="true" className="chev-right">›</span></span>
            </Link>
          </li>
        ))}
      </ul>
    </section>
  );
}
