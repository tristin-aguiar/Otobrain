"use client";

import { useEffect, useState } from "react";

type Item = { id: string; label: string };

export function SectionJumpBar({ items }: { items: Item[] }) {
  const [active, setActive] = useState(items[0]?.id ?? "");

  useEffect(() => {
    if (items.length === 0) return;
    const obs = new IntersectionObserver(
      (entries) => {
        const vis = entries.find((e) => e.isIntersecting);
        if (vis) setActive(vis.target.id);
      },
      { rootMargin: "-30% 0px -60% 0px", threshold: 0.1 }
    );
    items.forEach((it) => {
      const el = document.getElementById(it.id);
      if (el) obs.observe(el);
    });
    return () => obs.disconnect();
  }, [items]);

  if (items.length === 0) return null;

  return (
    <nav className="jumpbar" aria-label="Sections">
      {items.map((it) => (
        <a
          key={it.id}
          href={`#${it.id}`}
          className={active === it.id ? "on" : ""}
          onClick={(e) => {
            e.preventDefault();
            document.getElementById(it.id)?.scrollIntoView({ behavior: "smooth", block: "start" });
            setActive(it.id);
          }}
        >
          {it.label}
        </a>
      ))}
    </nav>
  );
}
