"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import ThemeToggle from "./ThemeToggle";
import SearchBox from "./SearchBox";
import SignOutButton from "./SignOutButton";

type Item = { href: string; label: string };

const main: Item[] = [
  { href: "/", label: "Home" },
  { href: "/calendar", label: "My calendar" },
  { href: "/consult-guides", label: "Consult guides" },
  { href: "/study", label: "Study" },
  { href: "/this-week", label: "This week" },
];
const libraryAll: Item[] = [
  { href: "/curriculum", label: "Curriculum" },
  { href: "/pathology", label: "Pathology" },
  { href: "/radiology", label: "Radiology" },
  { href: "/basic-science", label: "Basic science" },
];

export const isActive = (path: string, href: string) =>
  href === "/" ? path === "/" : path === href || path.startsWith(href + "/");

const Brand = () => (
  <Link href="/" className="brand">
    <svg className="brand-logo" viewBox="0 0 28 28" aria-hidden="true">
      <rect x="1" y="1" width="26" height="26" rx="7" fill="var(--accent)" />
      <path d="M10 19c0-6 2-10 5-10s4 2 4 4-2 3-3 4-1 3-3 3" fill="none" stroke="var(--on-accent)" strokeWidth="2" strokeLinecap="round" />
    </svg>
    <span className="brand-text">
      <span className="brand-name">Otobrain</span>
      <span className="brand-sub">Otolaryngology–HNS</span>
    </span>
  </Link>
);

export default function Sidebar({
  name,
  program,
  isAdmin,
  theme,
  hiddenSections,
}: {
  name: string;
  program: string | null;
  isAdmin: boolean;
  theme: "light" | "dark";
  hiddenSections: string[];
}) {
  const path = usePathname();
  const library = libraryAll.filter((it) => !hiddenSections.includes(it.href.slice(1)));
  const link = (it: Item) => {
    const active = isActive(path, it.href);
    return (
      <Link key={it.href} href={it.href} className={"nav-link" + (active ? " active" : "")} aria-current={active ? "page" : undefined}>
        {it.label}
      </Link>
    );
  };
  return (
    <>
      {/* Phone: a slim top bar. Navigation lives in the bottom tab bar. */}
      <header className="topbar">
        <Brand />
        <Link href="/search" className="icon-btn" aria-label="Search">
          <svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true">
            <circle cx="9" cy="9" r="6" fill="none" stroke="currentColor" strokeWidth="1.8" />
            <path d="M13.5 13.5L17 17" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" />
          </svg>
        </Link>
      </header>

      {/* Desktop: the sidebar. */}
      <nav className="sidebar" aria-label="Main">
        <Brand />
        <SearchBox compact />
        <div className="nav-group">{(isAdmin ? [...main.slice(0, 2), { href: "/journal", label: "My Journal" }, ...main.slice(2)] : main).map(link)}</div>
        {library.length > 0 && (
          <div className="nav-group">
            <span className="nav-label">Shared library</span>
            {library.map(link)}
          </div>
        )}
        <div className="sidebar-foot">
          <ThemeToggle initial={theme} />
          <div className="row" style={{ gap: 10, padding: "12px 4px", borderTop: "1px solid var(--border)" }}>
            <div style={{ display: "flex", flexDirection: "column", flex: 1, minWidth: 0 }}>
              <Link href="/account" style={{ fontSize: 14, fontWeight: 500, color: "var(--ink)", textDecoration: "none" }}>
                {name}
              </Link>
              <span className="muted" style={{ fontSize: 12 }}>
                {isAdmin ? "Admin" : program || "Set your program"}
              </span>
            </div>
            <SignOutButton />
          </div>
        </div>
      </nav>
    </>
  );
}
