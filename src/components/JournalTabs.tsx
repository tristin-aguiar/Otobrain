"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef } from "react";

const TABS = [
  ["/journal", "Today"],
  ["/journal/plan", "Bootcamp plan"],
  ["/journal/reflections", "Reflections"],
  ["/journal/fitness", "Fitness"],
  ["/journal/books", "Books"],
  ["/journal/progress", "Progress"],
];

export default function JournalTabs() {
  const path = usePathname();
  const nav = useRef<HTMLElement>(null);
  // On a phone the tabs scroll sideways; bring the current one into view.
  useEffect(() => {
    const el = nav.current;
    const on = el?.querySelector<HTMLElement>('[aria-current="page"]');
    if (el && on) el.scrollLeft += on.getBoundingClientRect().left - el.getBoundingClientRect().left - (el.clientWidth - on.offsetWidth) / 2;
  }, [path]);
  return (
    <nav ref={nav} className="tabs journal-tabs" aria-label="Journal">
      {TABS.map(([href, label]) => (
        <Link key={href} href={href} className={"tab" + (path === href ? " on" : "")} aria-current={path === href ? "page" : undefined}>{label}</Link>
      ))}
    </nav>
  );
}
