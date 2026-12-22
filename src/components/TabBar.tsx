"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { isActive } from "./Sidebar";

// Phone and installed app: main navigation within thumb reach.
const ICON: Record<string, React.ReactNode> = {
  home: <path d="M3 9.5L10 4l7 5.5V16a1 1 0 0 1-1 1h-3.5v-4.5h-5V17H4a1 1 0 0 1-1-1z" />,
  guides: <><rect x="4" y="3" width="12" height="14" rx="2" /><path d="M7 7h6M7 10h6M7 13h3" /></>,
  library: <><path d="M4 4h3v12H4zM8.5 4h3v12h-3z" /><path d="M13 4.5l2.8-.7 2.4 11.6-2.8.7z" /></>,
  calendar: <><rect x="3" y="4.5" width="14" height="12.5" rx="2" /><path d="M3 8.5h14M7 3v3M13 3v3" /></>,
  journal: <><path d="M5 3h9a1.5 1.5 0 0 1 1.5 1.5v11A1.5 1.5 0 0 1 14 17H5z" /><path d="M5 3v14M8.5 7h4M8.5 10h4" /></>,
  me: <><circle cx="10" cy="7" r="3" /><path d="M4 17c.8-3 3.2-4.5 6-4.5s5.2 1.5 6 4.5" /></>,
};

const TABS = [
  { href: "/", label: "Home", icon: "home", match: ["/"] },
  { href: "/consult-guides", label: "Guides", icon: "guides", match: ["/consult-guides"] },
  { href: "/calendar", label: "Calendar", icon: "calendar", match: ["/calendar"] },
  { href: "/library", label: "Library", icon: "library", match: ["/library", "/curriculum", "/pathology", "/radiology", "/basic-science", "/this-week", "/study"] },
  { href: "/account", label: "Me", icon: "me", match: ["/account", "/admin"] },
];

// The journal is private to the admin for now.
const JOURNAL = { href: "/journal", label: "Journal", icon: "journal", match: ["/journal"] };

export default function TabBar({ isAdmin }: { isAdmin: boolean }) {
  const path = usePathname();
  const tabs = isAdmin ? [...TABS.slice(0, 3), JOURNAL, ...TABS.slice(3)] : TABS;
  return (
    <nav className="tabbar" aria-label="Main" style={{ gridTemplateColumns: `repeat(${tabs.length}, minmax(0, 1fr))` }}>
      {tabs.map((t) => {
        const on = t.match.some((m) => isActive(path, m));
        return (
          <Link key={t.href} href={t.href} className={"tabbar-item" + (on ? " on" : "")} aria-current={on ? "page" : undefined}>
            <svg width="22" height="22" viewBox="0 0 20 20" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round">
              {ICON[t.icon]}
            </svg>
            <span>{t.label}</span>
          </Link>
        );
      })}
    </nav>
  );
}
